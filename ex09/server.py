import socket
from utils import PORT_SERVER, handle_echo, open_server, serve_once

IP_SERVER = "::1"
ADDRESS_SERVER = (IP_SERVER, PORT_SERVER)

socket_server = open_server(ADDRESS_SERVER, socket.AF_INET6, backlog=1)
serve_once(socket_server, handle_echo)

