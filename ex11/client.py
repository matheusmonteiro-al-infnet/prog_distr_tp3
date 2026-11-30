import os
import sys
from utils import connect_client

FILE_NAME = sys.argv[1] if len(sys.argv) > 1 else "arquivo.txt"

with open(FILE_NAME, "rb") as file_in:
    content_bytes = file_in.read()
name = os.path.basename(FILE_NAME)
size = len(content_bytes)

print(f"nome: {name}")
print(f"tamanho: {size} bytes")
print(f"conteudo:\n{content_bytes.decode()}")

socket_client = connect_client()
socket_client.send((name + "\r\n").encode())
socket_client.send((str(size) + "\r\n").encode())
socket_client.send(content_bytes)
socket_client.close()
print("enviado em 3 chamadas send")

