import unittest
from unittest.mock import patch

from security.security_tls import open_tls_connection, start_tls_server


class TestTLSPortValidation(unittest.IsolatedAsyncioTestCase):

    @patch("security.security_tls.asyncio.open_connection")
    @patch("security.security_tls.create_client_context")
    async def test_client_rejects_boolean_and_decimal_ports(
        self, mock_context, mock_connect
    ):
        for port in (True, False, 5000.5):
            with self.subTest(port=port):
                with self.assertRaises(ValueError):
                    await open_tls_connection("localhost", port, "ca.pem")

    @patch("security.security_tls.asyncio.start_server")
    @patch("security.security_tls.create_server_context")
    async def test_server_rejects_boolean_and_decimal_ports(
        self, mock_context, mock_start
    ):
        callback = lambda reader, writer: None

        for port in (True, False, 5000.5):
            with self.subTest(port=port):
                with self.assertRaises(ValueError):
                    await start_tls_server(
                        callback, "localhost", port,
                        "server.crt", "server.key"
                    )


if __name__ == "__main__":
    unittest.main()
