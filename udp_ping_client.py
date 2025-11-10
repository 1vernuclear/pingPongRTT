import socket
import time

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Server address
server_address = ('localhost', 12345)

# Send 'ping' and measure RTT
message = b'ping'
start_time = time.time()  # Record send time
sock.sendto(message, server_address)

# Receive 'pong'
data, _ = sock.recvfrom(4096)
end_time = time.time()  # Record receive time

if data.decode().lower() == 'pong':
    rtt = (end_time - start_time) * 1000  # Convert to milliseconds
    print(f"Received 'pong' after {rtt:.2f} ms RTT")
else:
    print("Unexpected response:", data.decode())

sock.close()