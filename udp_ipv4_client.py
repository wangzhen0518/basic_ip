import socket

import utils

address = utils.get_server_address_from_env()

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.connect(address)
client.send(b"Hello using tailscale")
client.close()
