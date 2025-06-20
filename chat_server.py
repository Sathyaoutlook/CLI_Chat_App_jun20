import socket
import threading

def receive_messages(client_socket):
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            print(f"\nFriend: {msg}")
        except:
            print("❌ Connection lost.")
            break

def main():
    host = '0.0.0.0'
    port = 5000

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(1)

    print(f"📡 Waiting for connection on port {port}...")
    client_socket, addr = server.accept()
    print(f"✅ Connected with {addr}")

    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    while True:
        msg = input("You: ")
        client_socket.send(msg.encode())

if __name__ == "__main__":
    main()
