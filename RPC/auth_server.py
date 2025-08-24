from xmlrpc.server import SimpleXMLRPCServer

users = {
    "admin": "1234",
    "alice": "password",
    "bob": "qwerty"
}

def authenticate(username, password):
    if users.get(username) == password:
        return "AUTH_SUCCESS"
    else:
        return "AUTH_FAILED"

def start_auth_server():
    server = SimpleXMLRPCServer(("localhost", 9000))
    print("[AuthServer] XML-RPC Server listening on port 9000...")
    server.register_function(authenticate, "authenticate")
    server.serve_forever()

if __name__ == "__main__":
    start_auth_server()
