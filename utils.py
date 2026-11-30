import multiprocessing
import os
import socket
import time

IP_SERVER = "127.0.0.1"
PORT_SERVER = 12345
ADDRESS_SERVER = (IP_SERVER, PORT_SERVER)
N_BUFFER = 1024
N_BUFFER_MAX = 65536
N_BACKLOG = 5
TIMEOUT = 0.5
DELAY = 1

TYPE_HTML = "text/html; charset=utf-8"
TYPE_TEXT = "text/plain; charset=utf-8"
PAGES = {"/": "RAIZ", "/health": "HEALTH"}

def open_server(address=ADDRESS_SERVER, network=socket.AF_INET, backlog=N_BACKLOG):
    socket_server = socket.socket(network, socket.SOCK_STREAM)
    socket_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    socket_server.bind(address)
    socket_server.listen(backlog)
    print(f"servidor TCP em {address[0]}:{address[1]}")
    return socket_server

def serve_forever(socket_server, handle, concurrent=False):
    while True:
        socket_client, address_client = socket_server.accept()
        if not concurrent:
            handle(socket_client, address_client)
            continue
        process = multiprocessing.Process(
            target=handle, args=(socket_client, address_client))
        process.start()
        socket_client.close()

def serve_once(socket_server, handle):
    socket_client, address_client = socket_server.accept()
    handle(socket_client, address_client)
    socket_server.close()

def connect_client(address=ADDRESS_SERVER, network=socket.AF_INET):
    socket_client = socket.socket(network, socket.SOCK_STREAM)
    socket_client.connect(address)
    print(f"socket local do cliente: {socket_client.getsockname()}")
    return socket_client

def tcp_echo_client(message, address=ADDRESS_SERVER, network=socket.AF_INET):
    socket_client = connect_client(address, network)
    print(f"enviando {len(message)} bytes")
    socket_client.sendall(message.encode())
    response_bytes = socket_client.recv(N_BUFFER)
    print(f"resposta do servidor: {response_bytes.decode()}")
    socket_client.close()

def log(address_client, text):
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] pid {os.getpid()}  "
          f"{address_client[0]}:{address_client[1]}  {text}")

def handle_echo(socket_client, address_client):
    while True:
        message_bytes = socket_client.recv(N_BUFFER)
        if not message_bytes:
            break
        log(address_client, message_bytes.decode())
        socket_client.sendall(message_bytes)
    socket_client.close()

def http_response(status, body_text, content_type=TYPE_TEXT):
    body = (body_text + "\n").encode()
    head = (
        f"HTTP/1.1 {status}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"Content-Length: {len(body)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )
    return head.encode() + body

def parse_request(request):
    fields = request.split("\r\n")[0].split(" ")
    method = fields[0] if fields else ""
    path = fields[1] if len(fields) > 1 else ""
    return method, path

def build_page(title):
    return f"<html><body><h1>{title}</h1></body></html>"

def handle_pages(socket_client, address_client):
    request = socket_client.recv(N_BUFFER).decode()
    method, path = parse_request(request)
    log(address_client, f"{method} {path}  {socket_client}")
    if method != "GET":
        response = http_response("400 Bad Request", build_page("BAD REQUEST"), TYPE_HTML)
    elif path in PAGES:
        response = http_response("200 OK", build_page(PAGES[path]), TYPE_HTML)
    else:
        response = http_response("404 Not Found", build_page("NOT FOUND"), TYPE_HTML)
    time.sleep(DELAY)
    socket_client.sendall(response)
    socket_client.close()

def connect_code(host, port, timeout=TIMEOUT):
    socket_test = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_test.settimeout(timeout)
    start = time.time()
    code = socket_test.connect_ex((host, port))
    elapsed = (time.time() - start) * 1000
    socket_test.close()
    return code, elapsed

