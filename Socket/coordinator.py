import socket
import json

def coordinator():
    host = "127.0.0.1"
    port = 5000

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))
    print("[Coordinator] Connected to Auth Server")

    # Send credentials
    credentials = {"username": "alice", "password": "password"}
    client_socket.send(json.dumps(credentials).encode())

    response = json.loads(client_socket.recv(1024).decode())
    print("[Coordinator] Response:", response)

    client_socket.close()

if __name__ == "__main__":
    coordinator()
