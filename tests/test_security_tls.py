import asyncio
import ssl
import unittest
from unittest.mock import MagicMock, patch

from security.security_tls import (
    create_client_context,
    create_server_context,
    open_tls_connection,
)


class TestSecurityTLS(unittest.TestCase):

    @patch("security.security_tls.ssl.create_default_context")
    def test_client_context_verifies_server_certificate(self, mock_create):
        context = MagicMock()
        mock_create.return_value = context

        result = create_client_context("ca.pem")

        mock_create.assert_called_once_with(
            purpose=ssl.Purpose.SERVER_AUTH,
            cafile="ca.pem"
        )
        self.assertIs(result, context)
        self.assertEqual(context.minimum_version, ssl.TLSVersion.TLSv1_2)
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)

    def test_client_context_requires_ca_file(self):
        with self.assertRaises(ValueError):
            create_client_context(None)

    @patch("security.security_tls.ssl.SSLContext")
    def test_server_context_loads_certificate(self, mock_ssl_context):
        context = MagicMock()
        mock_ssl_context.return_value = context

        result = create_server_context("server.crt", "server.key")

        mock_ssl_context.assert_called_once_with(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain.assert_called_once_with(
            certfile="server.crt",
            keyfile="server.key"
        )
        self.assertIs(result, context)
        self.assertEqual(context.minimum_version, ssl.TLSVersion.TLSv1_2)

    def test_server_context_requires_certificate_and_key(self):
        with self.assertRaises(ValueError):
            create_server_context(None, "server.key")

        with self.assertRaises(ValueError):
            create_server_context("server.crt", None)

    def test_mutual_tls_requires_ca_file(self):
        with self.assertRaises(ValueError):
            create_server_context(
                "server.crt",
                "server.key",
                require_client_cert=True
            )

    @patch("security.security_tls.ssl.SSLContext")
    def test_server_context_can_require_client_certificate(
        self, mock_ssl_context
    ):
        context = MagicMock()
        mock_ssl_context.return_value = context

        create_server_context(
            "server.crt",
            "server.key",
            cafile="ca.pem",
            require_client_cert=True
        )

        context.load_verify_locations.assert_called_once_with(cafile="ca.pem")
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)

    def test_connection_rejects_invalid_host_and_port(self):
        async def check_invalid_values():
            with self.assertRaises(ValueError):
                await open_tls_connection("", 5000, "ca.pem")

            with self.assertRaises(ValueError):
                await open_tls_connection("localhost", 0, "ca.pem")

            with self.assertRaises(ValueError):
                await open_tls_connection("localhost", 65536, "ca.pem")

        asyncio.run(check_invalid_values())

    @patch("security.security_tls.asyncio.open_connection")
    @patch("security.security_tls.create_client_context")
    def test_connection_uses_tls_context(
        self, mock_context, mock_open_connection
    ):
        async def check_connection():
            mock_context.return_value = MagicMock()
            mock_open_connection.return_value = ("reader", "writer")

            result = await open_tls_connection(
                "localhost",
                5000,
                "ca.pem"
            )

            self.assertEqual(result, ("reader", "writer"))
            mock_open_connection.assert_awaited_once_with(
                "localhost",
                5000,
                ssl=mock_context.return_value,
                server_hostname="localhost"
            )

        asyncio.run(check_connection())


if __name__ == "__main__":
    unittest.main()
