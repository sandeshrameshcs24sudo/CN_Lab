import socket
import os
import threading

HOST = "127.0.0.1"
PORT = 65432

# Create a sample file if it does not exist
if not os.path.isfile("ksa.txt"):
    with open("ksa.txt", "w") as f:
        f.write("Welcome to Computer Networks Lab.\n")
        f.write("This is a TCP file transfer program.\n")

def tcp_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()

        print(f"Server listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()

            with conn:
                print(f"Connected by {addr}")
                filename = conn.recv(1024).decode().strip()

                print(f"Client requested file: {filename}")

                if os.path.isfile(filename):
                    with open(filename, "r") as f:
                        content = f.read()
                    conn.sendall(content.encode())
                else:
                    conn.sendall(b"File not found.")

threading.Thread(target=tcp_server, daemon=True).start()