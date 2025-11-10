import socket

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to address and port
server_address = ('localhost', 12345)
sock.bind(server_address)

print("Pong server is listening...")

while True:
    # Receive message
    data, address = sock.recvfrom(4096)
    if data.decode().lower() == 'ping':
        print(f"Received 'ping' from {address}, sending 'pong'")
        sock.sendto(b'pong', address)
    else:
        print(f"Ignoring unknown message: {data.decode()} from {address}")