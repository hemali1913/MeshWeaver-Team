# MeshWeaver Secure Transport Plan

## 1. Overview

MeshWeaver uses Python's built-in `ssl` module to provide secure TCP communication.

TLS protects TCP data by encrypting communication and verifying the identity of the server through trusted certificates.

The minimum supported TLS version is TLS 1.2.

## 2. Client-side security

The TLS client context:

- Requires a trusted CA certificate.
- Verifies the server certificate.
- Checks the server hostname.
- Rejects connections when certificate verification fails.

Use `open_tls_connection()` from `security/security_tls.py` to open a verified TLS TCP connection.

## 3. Server-side security

The TLS server context:

- Loads the server certificate and private key.
- Supports TLS 1.2 or newer.
- Can be configured to require a trusted client certificate.

When client certificate verification is enabled, the server checks certificates against the configured CA.

## 4. Certificate management

MeshWeaver does not include production certificates or private keys.

For deployment:

- Obtain certificates from a trusted Certificate Authority or create a trusted local CA for testing.
- Keep private keys secret.
- Never commit private keys or production certificates to GitHub.
- Configure certificate paths securely through the deployment environment.

## 5. UDP security limitation

The existing MeshWeaver networking module uses UDP datagrams.

Ordinary TLS does not protect UDP communication. Therefore, the current UDP messages are not encrypted by the TLS module.

For secure UDP communication, the project would need DTLS or another authenticated and encrypted protocol.

## 6. Security status

| Feature | Status |
|---|---|
| TLS over TCP | Supported |
| Minimum TLS version 1.2 | Configured |
| Server certificate verification | Supported |
| Server hostname verification | Enabled |
| Server-side client certificate requirement | Optional |
| Existing UDP encryption | Not implemented |
| Production certificates | Must be configured separately |

## 7. Important note

The TLS module is a separate secure TCP transport component. It does not automatically replace or encrypt the existing UDP networking implementation.
