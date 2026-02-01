import socket

import utils

address = utils.get_server_address_from_env()
client = socket.socket()
client.connect(address)
client.send(b"Hello using tcp_ipv4_client")
client.close()
