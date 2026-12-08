
import socket

HOST = "127.0.0.1"
PORT = 5001

# Create TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

try:
    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    # Get domain name
    domain = input("Enter domain name: ").strip()

    # Send domain name
    client_socket.sendall(domain.encode())

    # Receive IP address
    response = client_socket.recv(4096).decode()

    print("\nDNS Resolution Result:")
    print(response)

except ConnectionRefusedError:
    print("Error: DNS server is not running.")
except OSError as error:
    print("Network error:", error)
finally:
    client_socket.close()
