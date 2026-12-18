"""Run the MeshWeaver final audit on Windows, macOS, or Linux.

From the repository root:
    python final_audit.py

The UDP audit starts and stops its own local test server. The failover check is
explicitly a local/in-process simulation, not a multi-machine network test.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = sys.executable
RESULTS: list[tuple[str, bool]] = []


def record(name: str, passed: bool, output: str = "") -> None:
    RESULTS.append((name, passed))
    print(f"\n{'PASS' if passed else 'FAIL'}: {name}")
    if output.strip():
        print(output.rstrip())


def run_command(\n    name: str,\n    command: list[str],\n    timeout: int = 180,\n    required_output: tuple[str, ...] = (),\n    forbidden_output: tuple[str, ...] = (),\n) -> subprocess.CompletedProcess[str] | None:
    print(f"\n--- {name} ---")
    try:
        result = subprocess.run(
            command,
            cwd=ROOT,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        output = (exc.stdout or "") + (exc.stderr or "")
        record(name, False, output + "\nCommand timed out.")
        return None
    except OSError as exc:
        record(name, False, str(exc))
        return None

    output = result.stdout + result.stderr
    record(name, result.returncode == 0, output)
    return result


def audit_failover_demo() -> None:
    print("\n--- Local failover demonstration ---")
    try:
        result = subprocess.run(
            [PYTHON, "meshweaver_cli.py"],
            cwd=ROOT,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=60,
            check=False,
        )
        if result.returncode != 0:
            record("Local failover demonstration", False, result.stdout + result.stderr)
            return

        summary = json.loads(result.stdout)
        metrics = summary.get("cluster_metrics", {})
        checks = {
            "one failover event": metrics.get("failover_count") == 1,
            "one reroute event": metrics.get("reroute_count") == 1,
            "two completed demo tasks": metrics.get("task_counts", {}).get("COMPLETED") == 2,
        }
        details = "\n".join(
            f"{'PASS' if ok else 'FAIL'}: {label}" for label, ok in checks.items()
        )
        record("Local failover demonstration", all(checks.values()), details)
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
        record("Local failover demonstration", False, str(exc))


def audit_live_udp() -> None:
    print("\n--- Live UDP protocol audit ---")
    server = None
    try:
        server = subprocess.Popen(
            [PYTHON, "-m", "network.network_server"],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        # Give the local UDP server time to bind before sending test datagrams.
        time.sleep(1.5)
        if server.poll() is not None:
            record("Live UDP protocol audit", False, "UDP server exited before the audit started.")
            return

        result = subprocess.run(
            [PYTHON, "-m", "network.network_extended_audit"],
            cwd=ROOT,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=30,
            check=False,
        )
        record("Live UDP protocol audit", result.returncode == 0, result.stdout + result.stderr)
    except (OSError, subprocess.TimeoutExpired) as exc:
        record("Live UDP protocol audit", False, str(exc))
    finally:
        if server is not None and server.poll() is None:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait(timeout=5)


def main() -> int:
    print("========== MESHWEAVER FINAL AUDIT ==========")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Project root: {ROOT}")

    run_command(
        "Python syntax compilation",
        [PYTHON, "-m", "compileall", "-q", "."],
        timeout=120,
    )
    run_command(
        "Automated pytest suite",
        [PYTHON, "-m", "pytest", "-q"],
        timeout=240,
    )
    run_command(
        "DHT node and XOR-distance audit",
        [PYTHON, "-m", "discovery.mesh_audit"],
        timeout=60,
    )
    audit_failover_demo()
    audit_live_udp()

    passed = sum(status for _, status in RESULTS)
    total = len(RESULTS)
    print("\n========== FINAL SUMMARY ==========")
    for name, status in RESULTS:
        print(f"{'PASS' if status else 'FAIL'}: {name}")
    print(f"\nChecks passed: {passed}/{total}")

    if passed != total:
        print("Some checks failed. Review the output above before reporting project completion.")
        return 1

    print("All configured final audit checks passed.")
    print("Note: failover is a local simulation; multi-machine failover is not verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
