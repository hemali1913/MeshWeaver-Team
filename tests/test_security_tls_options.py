import unittest

from security.security_tls import create_server_context


class TestTLSSecurityOptions(unittest.TestCase):

    def test_rejects_non_boolean_client_certificate_option(self):
        for value in ("yes", 1, None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    create_server_context(
                        "server.crt",
                        "server.key",
                        cafile="ca.pem",
                        require_client_cert=value
                    )


if __name__ == "__main__":
    unittest.main()
