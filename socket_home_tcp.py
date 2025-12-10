import socket
import threading
import time


def serv():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 9000))
    server_socket.listen(5)
    print("Server started")
    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Connection from:{client_address}")
        while True:
            try:
                data = client_socket.recv(1024)
                if not data:
                    break
                text = data.decode()
                print(f"Server: {text}")
                reply = f"You say: {text}"
                client_socket.send(reply.encode())
            except ConnectionResetError:
                break
        client_socket.close()
        print("Client disconnected.\n")

def client1():

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 9000))
    try:
        while True:
            time.sleep(1)
            msg = input("Enter your message:\n")
            if not msg.strip():
                print("Empty message skipped.")
                continue
            client.send(msg.encode())
            data = client.recv(1024)
            print("Server message:", data.decode())
    except (ConnectionResetError, BrokenPipeError):
        print("Lost connection to server.")
    finally:
        client.close()
        print("Client closed.")

if __name__ == '__main__':

    thread1 = threading.Thread(target=serv)
    thread1.start()
client1()