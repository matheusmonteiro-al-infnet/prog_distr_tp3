import random
import socket
import string
from utils import ADDRESS_SERVER, N_BUFFER_MAX

N_MESSAGES = 10
SIZE_MIN = 10
SIZE_MAX = 2000

socket_client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

for id_message in range(1, N_MESSAGES + 1):
    size = random.randint(SIZE_MIN, SIZE_MAX)
    content = "".join(random.choices(string.ascii_lowercase, k=size))
    message = f"{id_message} - {content}"
    message_bytes = message.encode()
    socket_client.sendto(message_bytes, ADDRESS_SERVER)
    response_bytes, _ = socket_client.recvfrom(N_BUFFER_MAX)
    print(f"id {id_message} enviado {len(message_bytes)} bytes recebido {len(response_bytes)} bytes igual {response_bytes == message_bytes}")

socket_client.close()

