import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode()
            print("\nChat:..", message)
        except:
            print("Disconnected from server")
            sock.close()
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    print("Connected to server")

    thread = threading.Thread(
        target=receive_messages,
        args=(client,)
    )
    thread.start()

    while True:
        msg = input()
        client.send(msg.encode())

if __name__ == "__main__":
    start_client()