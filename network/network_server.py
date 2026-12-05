"""MeshWeaver UDP server supporting PING/PONG and DHT JOIN discovery.

UDP is not encrypted by the TLS-over-TCP helper in security/security_tls.py.
"""
import asyncio
import json
import logging
import os
import secrets
from typing import Any, Optional, Tuple

SERVER_IP = os.getenv("MESHWEAVER_SERVER_IP", "127.0.0.1")
try:
    SERVER_PORT = int(os.getenv("MESHWEAVER_SERVER_PORT", "5000"))
except ValueError as exc:
    raise ValueError("MESHWEAVER_SERVER_PORT must be an integer.") from exc
if not 1 <= SERVER_PORT <= 65535:
    raise ValueError("MESHWEAVER_SERVER_PORT must be between 1 and 65535.")

SERVER_NAME = "meshweaver-server"
SERVER_NODE_ID = secrets.token_hex(20)
MAX_DATAGRAM_SIZE = 65507
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")


class UDPServer(asyncio.DatagramProtocol):
    """Receive validated JSON datagrams and respond to supported control messages."""

    def __init__(self) -> None:
        self.transport: Optional[asyncio.DatagramTransport] = None
        self.messages_received = 0
        self.responses_sent = 0
        self.ping_requests = 0
        self.invalid_messages = 0
        self.errors_sent = 0

    def connection_made(self, transport: asyncio.BaseTransport) -> None:
        self.transport = transport  # type: ignore[assignment]
        address = transport.get_extra_info("sockname")
        logging.info("MeshWeaver UDP server running at %s:%s (node %s)", address[0], address[1], SERVER_NODE_ID)

    def datagram_received(self, data: bytes, addr: Tuple[str, int]) -> None:
        self.messages_received += 1
        if len(data) > MAX_DATAGRAM_SIZE:
            self.invalid_messages += 1
            self._send_error("Datagram is too large", addr)
            return
        try:
            message: Any = json.loads(data.decode("utf-8"))
        except UnicodeDecodeError:
            self.invalid_messages += 1
            self._send_error("Message must use UTF-8 encoding", addr)
            return
        except json.JSONDecodeError:
            self.invalid_messages += 1
            self._send_error("Invalid JSON message", addr)
            return
        if not isinstance(message, dict):
            self.invalid_messages += 1
            self._send_error("Message must be a JSON object", addr)
            return
        self._handle_message(message, addr)

    def _handle_message(self, message: dict, addr: Tuple[str, int]) -> None:
        message_type = message.get("type")
        if message_type == "PING":
            self.ping_requests += 1
            self._send_response({
                "type": "PONG",
                "node_id": SERVER_NODE_ID,
                "status": "success",
                "message": "Server is active",
            }, addr)
        elif message_type == "JOIN":
            self._send_response({
                "type": "JOIN_RESPONSE",
                "status": "success",
                "node_info": {
                    "node_id": SERVER_NODE_ID,
                    "host": SERVER_IP,
                    "port": SERVER_PORT,
                },
                "message": "Node discovery successful",
            }, addr)
        else:
            self.invalid_messages += 1
            self._send_error(f"Unsupported message type: {message_type!r}", addr)

    def _send_error(self, error_message: str, addr: Tuple[str, int]) -> None:
        self.errors_sent += 1
        self._send_response({
            "type": "ERROR",
            "node_id": SERVER_NODE_ID,
            "status": "failed",
            "message": error_message,
        }, addr)

    def _send_response(self, response: dict, addr: Tuple[str, int]) -> None:
        if self.transport is None:
            logging.warning("Cannot send response: UDP transport is not available.")
            return
        try:
            payload = json.dumps(response).encode("utf-8")
            self.transport.sendto(payload, addr)
            self.responses_sent += 1
            logging.info("Sent response: %s", response)
        except (TypeError, ValueError) as exc:
            logging.error("Response JSON encoding error: %s", exc)
        except OSError as exc:
            logging.error("UDP sending error: %s", exc)

    def error_received(self, exc: Exception) -> None:
        logging.error("UDP socket error: %s", exc)

    def connection_lost(self, exc: Optional[Exception]) -> None:
        if exc is not None:
            logging.error("Connection closed with error: %s", exc)
        logging.info("UDP server connection closed.")
        logging.info("Messages received: %s", self.messages_received)
        logging.info("Responses sent: %s", self.responses_sent)
        logging.info("PING requests: %s", self.ping_requests)
        logging.info("Invalid messages: %s", self.invalid_messages)
        logging.info("Error responses: %s", self.errors_sent)


async def start_server(host: str = SERVER_IP, port: int = SERVER_PORT) -> None:
    loop = asyncio.get_running_loop()
    transport, _protocol = await loop.create_datagram_endpoint(
        UDPServer, local_addr=(host, port)
    )
    try:
        await asyncio.Future()
    finally:
        transport.close()


def main() -> None:
    try:
        asyncio.run(start_server())
    except KeyboardInterrupt:
        logging.info("MeshWeaver UDP server stopped.")
    except (OSError, ValueError) as exc:
        logging.error("Could not start UDP server: %s", exc)


if __name__ == "__main__":
    main()
