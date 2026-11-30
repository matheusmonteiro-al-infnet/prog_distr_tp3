import time
from utils import IP_SERVER, connect_code

RANGES = [(20, 25), (12340, 12350)]

start = time.time()
open_ports = []
total = 0
for port_start, port_end in RANGES:
    for port in range(port_start, port_end + 1):
        total += 1
        code, _ = connect_code(IP_SERVER, port)
        if code == 0:
            open_ports.append(port)
            print(f"porta {port} aberta")
elapsed = time.time() - start

print(f"\nhost {IP_SERVER}")
print(f"intervalos: {', '.join(f'{a}-{b}' for a, b in RANGES)} ({total} portas)")
print(f"portas abertas: {open_ports}")
print(f"tempo total: {elapsed:.2f} s")

