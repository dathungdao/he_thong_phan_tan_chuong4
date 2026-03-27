import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(('0.0.0.0', 5001))

print("UDP server running...")

while True:
    data, addr = server.recvfrom(1024)
    print(f"{addr}: {data.decode()}")
    server.sendto(data, addr)