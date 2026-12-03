"""
=============================================================================
B.M.S. COLLEGE OF ENGINEERING, BENGALURU-19
(Autonomous College Affiliated to VTU)
Department of Computer Science and Engineering
Computer Networks Laboratory (Cycle 2 - Part B)

Program 14: Client-Server File Transfer using TCP Stream Sockets
Student Name : Sharan S
USN          : 1BM24CS264
Section      : 5J
=============================================================================
"""

import socket
import os
import threading
import time
import sys

HOST = "127.0.0.1"
PORT = 65432

def create_sample_files():
    if not os.path.exists("sample.txt"):
        with open("sample.txt", "w", encoding="utf-8") as f:
            f.write("Hello World!\nWelcome to Computer Networks Lab.\nThis is a TCP File Transfer Program.\n")
    if not os.path.exists("notes.txt"):
        with open("notes.txt", "w", encoding="utf-8") as f:
            f.write("Computer Networks Laboratory\nExperiment: File Transfer\nProtocol: TCP\nStudent: Sharan S (1BM24CS264)\n")

def run_server():
    create_sample_files()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"[TCP Server] Listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            with conn:
                print(f"[TCP Server] Connection established with {addr}")
                filename = conn.recv(1024).decode().strip()
                print(f"[TCP Server] Client requested file: '{filename}'")

                if os.path.isfile(filename):
                    with open(filename, "r", encoding="utf-8") as f:
                        content = f.read()
                    conn.sendall(content.encode("utf-8"))
                    print(f"[TCP Server] Successfully sent '{filename}' to client.")
                else:
                    conn.sendall(b"ERROR: File not found on server.")
                    print(f"[TCP Server] File '{filename}' not found.")

def run_client(requested_file="sample.txt"):
    time.sleep(0.5)
    print(f"\n[TCP Client] Connecting to {HOST}:{PORT}...")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        print(f"[TCP Client] Connected successfully.")
        print(f"[TCP Client] Requesting file: '{requested_file}'")
        client_socket.sendall(requested_file.encode("utf-8"))

        data = client_socket.recv(4096).decode("utf-8")
        print("\n--- Received File Content ---")
        print(data.strip())
        print("-----------------------------\n")

if __name__ == "__main__":
    create_sample_files()
    if len(sys.argv) > 1 and sys.argv[1] == "--server":
        run_server()
    elif len(sys.argv) > 1 and sys.argv[1] == "--client":
        fname = sys.argv[2] if len(sys.argv) > 2 else "sample.txt"
        run_client(fname)
    else:
        # Standalone demonstration
        print("=" * 65)
        print("CN LAB - PROGRAM 14: TCP SOCKET CLIENT-SERVER FILE TRANSFER")
        print("USN: 1BM24CS264 | Student: Sharan S | Section: 5J")
        print("=" * 65)
        server_thread = threading.Thread(target=run_server, daemon=True)
        server_thread.start()
        time.sleep(0.5)
        run_client("sample.txt")
        time.sleep(0.5)
        print("[Demo Completed] TCP file transfer session finished.")
