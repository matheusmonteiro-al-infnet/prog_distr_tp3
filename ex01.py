import socket
from utils import PORT_SERVER

IP_SERVER = "localhost"
ADDRESS_SERVER = (IP_SERVER, PORT_SERVER)
SOCKETS = [
    ("AF_INET  + SOCK_STREAM", socket.AF_INET, socket.SOCK_STREAM),
    ("AF_INET  + SOCK_DGRAM ", socket.AF_INET, socket.SOCK_DGRAM),
    ("AF_INET6 + SOCK_STREAM", socket.AF_INET6, socket.SOCK_STREAM),
    ("AF_INET6 + SOCK_DGRAM ", socket.AF_INET6, socket.SOCK_DGRAM),
]

sockets_open = []
for label, network, transport in SOCKETS:
    socket_test = None
    try:
        socket_test = socket.socket(network, transport)
        socket_test.bind(ADDRESS_SERVER)
        if transport == socket.SOCK_STREAM:
            socket_test.listen(1)
        sockets_open.append(socket_test)
        print(f"{label} -> ok bind={socket_test.getsockname()}")
    except OSError as error:
        print(f"{label} -> erro errno={error.errno} {error.strerror}")
        if socket_test is not None:
            socket_test.close()

for socket_test in sockets_open:
    socket_test.close()

print(f"\nabertos {len(sockets_open)}/{len(SOCKETS)}, todos fechados com close()")

