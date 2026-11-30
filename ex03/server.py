from utils import handle_echo, open_server, serve_forever

if __name__ == "__main__":
    socket_server = open_server()
    serve_forever(socket_server, handle_echo, concurrent=True)

