import socket
from utils import ADDRESS_SERVER, IP_SERVER, N_BUFFER_MAX, PORT_SERVER

socket_server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
socket_server.bind(ADDRESS_SERVER)
print(f"servidor UDP em {IP_SERVER}:{PORT_SERVER}")

while True:
    message_bytes, (ip_client, port_client) = socket_server.recvfrom(N_BUFFER_MAX)
    message = message_bytes.decode()
    print(f"origem {ip_client}:{port_client} payload {len(message_bytes)} bytes")
    print(f"{message}")
    socket_server.sendto(message_bytes, (ip_client, port_client))

