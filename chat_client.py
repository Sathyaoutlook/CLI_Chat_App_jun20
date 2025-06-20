import socket
import threading

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            print(f"\nFriend: {msg}")
        except:
            print("❌ Connection lost.")
            break

def main():
    host = input("Enter server IP (e.g., 127.0.0.1): ")
    port = 5000

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))

    print("✅ Connected to chat server.")

    threading.Thread(target=receive_messages, args=(sock,), daemon=True).start()

    while True:
        msg = input("You: ")
        sock.send(msg.encode())

if __name__ == "__main__":
    main()
