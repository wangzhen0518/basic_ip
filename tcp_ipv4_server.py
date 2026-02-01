import socket

import config
import utils

address = utils.get_server_address_from_env()
server = socket.socket()
server.bind(address)
server.listen()
while True:
    client_socket, client_address = server.accept()
    data = client_socket.recv(config.BUFFER_SIZE)
    content = data.decode()
    print(f"receive: {content}")
