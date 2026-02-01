import os


def get_server_address_from_env() -> tuple[str, int]:
    if os.path.exists("./.env"):
        server_info = {}
        with open("./.env", "r", encoding="utf8") as f:
            for line in f.readlines():
                key, value = line.strip().split("=")
                server_info[key] = value
    else:
        server_info = os.environ

    if ("SERVER_IP" in server_info) and "SERVER_PORT" in server_info:
        server_ip = server_info["SERVER_IP"]
        server_port = int(server_info["SERVER_PORT"])
    else:
        raise ValueError(
            "Cannot found ip and port from .env file or environment variables"
        )

    return (server_ip, server_port)
