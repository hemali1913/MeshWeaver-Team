"""Run negative and positive UDP protocol checks against a live MeshWeaver server.

Start the server in another terminal:
    python -m network.network_server

Then run:
    python -m network.network_extended_audit

The audit checks PING/PONG, unsupported message types, malformed JSON, and
invalid UTF-8. It exits non-zero if any expected response is not received.
"""

import asyncio
import json
from typing import Any

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000
TIMEOUT_SECONDS = 3.0


class _ResponseProtocol(asyncio.DatagramProtocol):
    def __init__(self, loop: asyncio.AbstractEventLoop, payload: bytes) -> None:
        self.loop = loop
        self.payload = payload
        self.response: asyncio.Future[bytes] = loop.create_future()
        self.transport: asyncio.DatagramTransport | None = None

    def connection_made(self, transport: asyncio.BaseTransport) -> None:
        self.transport = transport  # type: ignore[assignment]
        self.transport.sendto(self.payload)

    def datagram_received(self, data: bytes, addr: Any) -> None:
        if not self.response.done():
            self.response.set_result(data)

    def error_received(self, exc: Exception) -> None:
        if not self.response.done():
            self.response.set_exception(exc)


async def _send_and_check(payload: bytes, label: str, expected_type: str) -> bool:
    loop = asyncio.get_running_loop()
    transport: asyncio.DatagramTransport | None = None

    try:
        transport, protocol = await loop.create_datagram_endpoint(
            lambda: _ResponseProtocol(loop, payload),
            remote_addr=(SERVER_IP, SERVER_PORT),
        )
        raw_response = await asyncio.wait_for(
            protocol.response,
            timeout=TIMEOUT_SECONDS,
        )
        response = json.loads(raw_response.decode("utf-8"))
        passed = isinstance(response, dict) and response.get("type") == expected_type
        print(f"[{'PASS' if passed else 'FAIL'}] {label}: received {response!r}")
        return passed
    except asyncio.TimeoutError:
        print(f"[FAIL] {label}: timed out waiting for {expected_type}")
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, RuntimeError) as exc:
        print(f"[FAIL] {label}: {exc}")
    finally:
        if transport is not None:
            transport.close()

    return False


async def main() -> int:
    print(f"MeshWeaver UDP protocol audit -> {SERVER_IP}:{SERVER_PORT}")
    tests = [
        (json.dumps({"type": "PING"}).encode("utf-8"), "PING/PONG", "PONG"),
        (json.dumps({"type": "UNSUPPORTED_AUDIT_MESSAGE"}).encode("utf-8"),
         "Unsupported message", "ERROR"),
        (b"{invalid json", "Malformed JSON", "ERROR"),
        (b"\xff\xfe", "Invalid UTF-8", "ERROR"),
    ]

    results = []
    for payload, label, expected in tests:
        results.append(await _send_and_check(payload, label, expected))

    passed = sum(results)
    print(f"\nUDP audit summary: {passed}/{len(results)} checks passed.")
    if passed != len(results):
        print("Check that the UDP server is running and reachable.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
