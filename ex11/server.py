from utils import N_BUFFER, log, open_server, serve_once

PREFIX_OUT = "recebido_"

def handle_file(socket_client, address_client):
    buffer_bytes = b""
    while buffer_bytes.count(b"\r\n") < 2:
        buffer_bytes += socket_client.recv(N_BUFFER)
    name_bytes, _, rest_bytes = buffer_bytes.partition(b"\r\n")
    size_bytes, _, content_bytes = rest_bytes.partition(b"\r\n")

    name = name_bytes.decode()
    size = int(size_bytes.decode())
    while len(content_bytes) < size:
        chunk = socket_client.recv(N_BUFFER)
        if not chunk:
            break
        content_bytes += chunk

    log(address_client, f"recebendo {name}")
    print(f"nome: {name}")
    print(f"tamanho: {size} bytes")
    print(f"recebido: {len(content_bytes)} bytes")
    print(f"conteudo:\n{content_bytes.decode()}")

    name_out = PREFIX_OUT + name
    with open(name_out, "wb") as file_out:
        file_out.write(content_bytes)
    print(f"salvo como {name_out}")
    socket_client.close()

socket_server = open_server(backlog=1)
serve_once(socket_server, handle_file)

