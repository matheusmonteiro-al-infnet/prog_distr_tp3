import errno
from utils import connect_code

TIMEOUT = 3
CASES = [
    ("porta aberta (servidor do ex03)", "127.0.0.1", 12345),
    ("porta fechada", "127.0.0.1", 5999),
    ("porta conhecida: SSH", "127.0.0.1", 22),
    ("porta conhecida: HTTPS", "google.com", 443),
    ("porta filtrada", "google.com", 81),
]

for label, host, port in CASES:
    code, elapsed = connect_code(host, port, TIMEOUT)
    name = "OK" if code == 0 else errno.errorcode.get(code, "?")
    print(f"{label:<32} {host}:{port:<5} codigo {code:<4} {name:<12} {elapsed:8.2f} ms")

