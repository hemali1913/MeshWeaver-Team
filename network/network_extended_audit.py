import asyncio
import json

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000
TIMEOUT = 3


class TestClient(asyncio.DatagramProtocol):

    def __init__(self, loop, data):
        self.loop = loop
        self.data = data
        self.future = loop.create_future()
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport
        transport.sendto(self.data)

    def datagram_received(self, data, addr):
        if not self.future.done():
            self.future.set_result(data)

    def error_received(self, exc):
        if not self.future.done():
            self.future.set_exception(exc)


async def send_test_message(data, test_name, expected):
    loop = asyncio.get_running_loop()

    transport, protocol = await loop.create_datagram_endpoint(
        lambda: TestClient(loop, data),
        remote_addr=(SERVER_IP, SERVER_PORT)
    )

    try:
        response = await asyncio.wait_for(
            protocol.future,
            timeout=TIMEOUT
        )

        message = json.loads(response.decode("utf-8"))

        print(f"\n{test_name}")
        print("Response:", message)

        if message.get("type") == expected:
            print("PASS")
            return True

        print("FAIL: Unexpected response")
        return False

    except asyncio.TimeoutError:
        print(f"\nFAIL: {test_name} - No response")
        return False

    except Exception as error:
        print(f"\nFAIL: {test_name} - {error}")
        return False

    finally:
        transport.close()


async def main():
    print("========== EXTENDED UDP NETWORK AUDIT ==========")

    tests = [
        (json.dumps({"type": "PING"}).encode("utf-8"),
         "PING test", "PONG"),

        (json.dumps({"type": "HELLO"}).encode("utf-8"),
         "Unknown message test", "ERROR"),

        (b"{invalid json",
         "Invalid JSON test", "ERROR"),

        (b"\xff\xfe",
         "Invalid UTF-8 test", "ERROR")
    ]

    passed = 0

    for data, name, expected in tests:
        result = await send_test_message(data, name, expected)
        if result:
            passed += 1

    print("\n========== AUDIT SUMMARY ==========")
    print(f"Tests passed: {passed}/{len(tests)}")


if __name__ == "__main__":
    asyncio.run(main())
