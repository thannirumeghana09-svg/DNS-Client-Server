
import socket

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

HOST = "127.0.0.1"
PORT = 5001

# Bind socket to address
server_socket.bind((HOST, PORT))

# Listen for connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    client_socket, address = server_socket.accept()
    print("Connected to:", address)

    try:
        domain = client_socket.recv(1024).decode().strip()
        print("Received domain:", domain)

        ip_addresses = socket.gethostbyname_ex(domain)[2]

        if ip_addresses:
            response = "IP Address(es): " + ", ".join(ip_addresses)
        else:
            response = "No IP address found."

    except socket.gaierror:
        response = "Error: Domain name could not be resolved."
    except UnicodeDecodeError:
        response = "Error: Invalid query received."

    client_socket.sendall(response.encode())
    print("Response sent:", response)

    client_socket.close()
