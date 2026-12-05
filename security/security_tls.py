"""TLS helpers for secure TCP communication in MeshWeaver.

TLS protects TCP streams. It does not secure the project's UDP datagrams.
"""

import asyncio
import ssl


def create_client_context(cafile):
    """Create a TLS client context that verifies the server certificate."""
    if not cafile:
        raise ValueError("A CA certificate file is required.")

    context = ssl.create_default_context(
        purpose=ssl.Purpose.SERVER_AUTH,
        cafile=cafile
    )
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED

    return context


def create_server_context(
    certfile,
    keyfile,
    cafile=None,
    require_client_cert=False
):
    """Create a TLS server context with optional client certificate checks."""
    if not isinstance(require_client_cert, bool):
        raise ValueError("Client certificate option must be a Boolean.")
    if not certfile or not keyfile:
        raise ValueError("Server certificate and private key are required.")

    if require_client_cert and not cafile:
        raise ValueError(
            "A CA certificate file is required for client verification."
        )

    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile=certfile, keyfile=keyfile)

    if require_client_cert:
        context.load_verify_locations(cafile=cafile)
        context.verify_mode = ssl.CERT_REQUIRED

    return context


async def open_tls_connection(
    host,
    port,
    cafile,
    server_hostname=None
):
    """Open a TCP connection protected by verified TLS."""
    if not host:
        raise ValueError("Server host is required.")

    if (
        isinstance(port, bool)
        or not isinstance(port, int)
        or not 1 <= port <= 65535
    ):
        raise ValueError("Port must be between 1 and 65535.")

    context = create_client_context(cafile)

    return await asyncio.open_connection(
        host,
        port,
        ssl=context,
        server_hostname=server_hostname or host
    )


async def start_tls_server(
    client_connected_cb,
    host,
    port,
    certfile,
    keyfile,
    cafile=None,
    require_client_cert=False,
    **kwargs
):
    """Start a TCP server protected by TLS."""
    if not host:
        raise ValueError("Server host is required.")

    if (
        isinstance(port, bool)
        or not isinstance(port, int)
        or not 1 <= port <= 65535
    ):
        raise ValueError("Port must be between 1 and 65535.")

    if not callable(client_connected_cb):
        raise ValueError("A valid client callback is required.")

    context = create_server_context(
        certfile=certfile,
        keyfile=keyfile,
        cafile=cafile,
        require_client_cert=require_client_cert
    )

    return await asyncio.start_server(
        client_connected_cb,
        host,
        port,
        ssl=context,
        **kwargs
    )
