import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    msg = input(">> ")
    client.sendto(msg.encode(), ('127.0.0.1', 5001))

    data, _ = client.recvfrom(1024)
    print("Reply:", data.decode())