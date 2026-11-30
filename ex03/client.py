import sys
from utils import tcp_echo_client

MESSAGE = sys.argv[1] if len(sys.argv) > 1 else "mensagem de teste"

tcp_echo_client(MESSAGE)

