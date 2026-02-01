import socket

import config
import utils

address = utils.get_server_address_from_env()
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(address)

while True:
    data, client_address = server.recvfrom(config.BUFFER_SIZE)
    content = data.decode()
    print(f"receive: {content}")
