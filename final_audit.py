
"""
WEEK 4 - MESHWEAVER FINAL AUDIT

Checks:
1. Python syntax
2. Complete pytest suite
3. DHT mesh audit
4. Cluster failover demonstration
5. Live UDP communication
"""

import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
results = []


def run_check(name, command, expected_text=None, timeout=120):
    print(f"\n{'=' * 60}")
    print(f"CHECK: {name}")
    print(f"{'=' * 60}")

    try:
        # Use UTF-8 to avoid Windows character encoding errors.
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"

        result = subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            timeout=timeout
        )

        output = result.stdout + result.stderr
        print(output)

        passed = result.returncode == 0

        if expected_text is not None:
            passed = passed and expected_text in output

        status = "PASS" if passed else "FAIL"
        print(f"RESULT: {status}")
        results.append((name, passed))

    except subprocess.TimeoutExpired:
        print("RESULT: FAIL - Command timed out")
        results.append((name, False))

    except Exception as error:
        print(f"RESULT: FAIL - {error}")
        results.append((name, False))


def main():
    print("\n========== MESHWEAVER WEEK 4 FINAL AUDIT ==========")

    # 1. Python syntax validation
    run_check(
        "Python syntax validation",
        [sys.executable, "-m", "compileall", "-q", "."]
    )

    # 2. Complete pytest suite
    run_check(
        "Complete pytest suite",
        [sys.executable, "-m", "pytest", "-q"],
        timeout=180
    )

    # 3. DHT mesh audit
    run_check(
        "DHT mesh audit",
        [sys.executable, "-m", "discovery.mesh_audit"],
        expected_text="PASS: XOR distance is symmetric"
    )

    # 4. Simulated cluster failover
    run_check(
        "Cluster failover demonstration",
        [sys.executable, "meshweaver_cli.py"],
        expected_text='"failover_count": 1'
    )

    # 5. Live UDP communication
    run_check(
        "Live UDP PING-PONG test",
        [sys.executable, "-m", "network.network_test_client"],
        expected_text="PASS: PING"
    )

    # Final summary
    print("\n========== FINAL AUDIT SUMMARY ==========")

    passed = sum(1 for _, status in results if status)
    total = len(results)

    for name, status in results:
        print(f"{'PASS' if status else 'FAIL'} : {name}")

    print(f"\nTotal checks passed: {passed}/{total}")

    if passed == total:
        print("ALL FINAL AUDIT CHECKS PASSED")
    else:
        print("SOME CHECKS FAILED - INVESTIGATION REQUIRED")


if __name__ == "__main__":
    main()
