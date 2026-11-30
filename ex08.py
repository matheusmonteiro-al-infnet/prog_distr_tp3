import ssl
from utils import N_BUFFER, http_response, log, open_server, serve_forever

CERT = "server.crt"
KEY = "server.key"
MESSAGE = "Resposta via TLS local"

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(CERT, KEY)

def handle_tls(socket_client, address_client):
    try:
        socket_tls = context.wrap_socket(socket_client, server_side=True)
    except ssl.SSLError as error:
        log(address_client, f"handshake TLS falhou: {error.reason}")
        socket_client.close()
        return
    socket_tls.recv(N_BUFFER)
    log(address_client, f"{socket_tls.version()}  {socket_tls.cipher()[0]}")
    socket_tls.sendall(http_response("200 OK", MESSAGE))
    socket_tls.close()

socket_server = open_server(backlog=1)
serve_forever(socket_server, handle_tls)

