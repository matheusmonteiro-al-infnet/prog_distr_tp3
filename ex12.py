from utils import N_BUFFER, http_response, log, open_server, parse_request, serve_forever

ROUTES = {"/": ("200 OK", "OK"), "/admin": ("403 Forbidden", "Forbidden")}
NOT_FOUND = ("404 Not Found", "Not Found")

def handle_routes(socket_client, address_client):
    request = socket_client.recv(N_BUFFER).decode()
    method, path = parse_request(request)
    status, text = ROUTES.get(path, NOT_FOUND)
    log(address_client, f"{method} {path}  -> {status}")
    socket_client.sendall(http_response(status, text))
    socket_client.close()

socket_server = open_server()
serve_forever(socket_server, handle_routes)

