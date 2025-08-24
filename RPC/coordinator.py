import xmlrpc.client

def coordinator():
    proxy = xmlrpc.client.ServerProxy("http://localhost:9000/")
    print("[Coordinator] Connected to Auth Server via XML-RPC")

    response = proxy.authenticate("bob", "qwerty")
    print("[Coordinator] Response:", response)

if __name__ == "__main__":
    coordinator()
