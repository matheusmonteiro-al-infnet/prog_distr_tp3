import socket
from utils import PORT_SERVER, tcp_echo_client

IP_SERVER = "::1"
ADDRESS_SERVER = (IP_SERVER, PORT_SERVER)
MESSAGE = "mensagem por IPv6"

tcp_echo_client(MESSAGE, ADDRESS_SERVER, socket.AF_INET6)

