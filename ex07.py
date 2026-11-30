import socket
import ssl

HOST = "www.google.com"
PORT = 443
ADDRESS_SERVER = (HOST, PORT)

context = ssl.create_default_context()
socket_tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket_tls = context.wrap_socket(socket_tcp, server_hostname=HOST)
socket_tls.connect(ADDRESS_SERVER)

certificate = socket_tls.getpeercert()
cipher = socket_tls.cipher()

print(f"host: {HOST}:{PORT}")
print(f"versao TLS: {socket_tls.version()}")
print(f"cipher negociado: {cipher[0]}  ({cipher[1]}, {cipher[2]} bits)")
print(f"issuer: {certificate['issuer']}")
print(f"validade: {certificate['notBefore']} ate {certificate['notAfter']}")
print("\ncertificado:")
for key, value in certificate.items():
    print(f"  {key}: {value}")

socket_tls.close()

pem = ssl.get_server_certificate(ADDRESS_SERVER)
print(f"\ncertificado em PEM:\n{pem}")

