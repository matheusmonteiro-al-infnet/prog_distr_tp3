from utils import N_BACKLOG, handle_pages, open_server, serve_forever

if __name__ == "__main__":
    socket_server = open_server(backlog=2 * N_BACKLOG)
    serve_forever(socket_server, handle_pages, concurrent=True)

