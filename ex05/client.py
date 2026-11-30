import sys
from utils import IP_SERVER, N_BUFFER_MAX, PORT_SERVER, connect_client

PATH = sys.argv[1] if len(sys.argv) > 1 else "/"

socket_client = connect_client()

request = (
    f"GET {PATH} HTTP/1.1\r\n"
    f"Host: {IP_SERVER}:{PORT_SERVER}\r\n"
    "Connection: close\r\n"
    "\r\n"
)

socket_client.sendall(request.encode())

response_bytes = b""

while True:
    chunk = socket_client.recv(N_BUFFER_MAX)
    if not chunk:
        break
    response_bytes += chunk
socket_client.close()

head_bytes, _, body_bytes = response_bytes.partition(b"\r\n\r\n")

lines = head_bytes.decode().split("\r\n")

print(f"status: {lines[0]}")
print("headers:")
for line in lines[1:]:
    print(f"{line}")
print("payload:")
print(body_bytes.decode())

