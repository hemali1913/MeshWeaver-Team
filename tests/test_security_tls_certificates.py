import ssl
import unittest
from unittest.mock import MagicMock, patch

from security.security_tls import create_server_context


class TestTLSCertificateFailures(unittest.TestCase):

    @patch("security.security_tls.ssl.SSLContext")
    def test_invalid_server_certificate_raises_ssl_error(self, mock_ssl):
        context = MagicMock()
        mock_ssl.return_value = context
        context.load_cert_chain.side_effect = ssl.SSLError(
            "Invalid server certificate"
        )

        with self.assertRaises(ssl.SSLError):
            create_server_context("invalid.crt", "server.key")

    @patch("security.security_tls.ssl.SSLContext")
    def test_invalid_ca_certificate_raises_ssl_error(self, mock_ssl):
        context = MagicMock()
        mock_ssl.return_value = context
        context.load_verify_locations.side_effect = ssl.SSLError(
            "Invalid CA certificate"
        )

        with self.assertRaises(ssl.SSLError):
            create_server_context(
                "server.crt",
                "server.key",
                cafile="invalid-ca.pem",
                require_client_cert=True
            )


if __name__ == "__main__":
    unittest.main()
