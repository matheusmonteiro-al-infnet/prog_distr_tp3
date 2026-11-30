from utils import handle_pages, open_server, serve_forever

socket_server = open_server()
serve_forever(socket_server, handle_pages)

