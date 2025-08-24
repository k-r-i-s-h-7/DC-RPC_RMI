import socket
import json

# Example "user database"
users = {
    "admin": "1234",
    "alice": "password",
    "bob": "qwerty"
}

def authenticate(username, password):
    return users.get(username) == password

def start_auth_server():
    host = "127.0.0.1"
    port = 5000

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)
    print(f"[AuthServer] Listening on {host}:{port}")

    conn, addr = server_socket.accept()
    print(f"[AuthServer] Connection from {addr}")

    while True:
        data = conn.recv(1024).decode()
        if not data:
            break

        try:
            request = json.loads(data)  # Expect {"username": "...", "password": "..."}
            username = request["username"]
            password = request["password"]

            if authenticate(username, password):
                response = {"status": "AUTH_SUCCESS"}
            else:
                response = {"status": "AUTH_FAILED"}

        except Exception as e:
            response = {"status": "ERROR", "message": str(e)}

        conn.send(json.dumps(response).encode())

    conn.close()

if __name__ == "__main__":
    start_auth_server()
