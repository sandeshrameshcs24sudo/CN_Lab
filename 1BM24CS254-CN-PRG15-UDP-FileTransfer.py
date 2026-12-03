"""
=============================================================================
B.M.S. COLLEGE OF ENGINEERING, BENGALURU-19
(Autonomous College Affiliated to VTU)
Department of Computer Science and Engineering
Computer Networks Laboratory (Cycle 2 - Part B)

Program 15: Client-Server File Transfer using UDP Datagram Sockets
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
PORT = 5005

def create_sample_files():
    if not os.path.exists("sample.txt"):
        with open("sample.txt", "w", encoding="utf-8") as f:
            f.write("Hello World!\nWelcome to Computer Networks Lab.\nThis is a File Transfer Program.\n")
    if not os.path.exists("notes.txt"):
        with open("notes.txt", "w", encoding="utf-8") as f:
            f.write("Computer Networks Laboratory\nExperiment: File Transfer\nProtocol: UDP\nStudent: Sharan S (1BM24CS264)\n")

def run_server():
    create_sample_files()
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
        server_socket.bind((HOST, PORT))
        print(f"[UDP Server] Listening on {HOST}:{PORT}")

        while True:
            filename_bytes, client_addr = server_socket.recvfrom(1024)
            filename = filename_bytes.decode("utf-8").strip()
            print(f"[UDP Server] Received request from {client_addr} for file: '{filename}'")

            if os.path.isfile(filename):
                with open(filename, "r", encoding="utf-8") as f:
                    data = f.read()
                server_socket.sendto(data.encode("utf-8"), client_addr)
                print(f"[UDP Server] Sent '{filename}' ({len(data)} bytes) to {client_addr}")
            else:
                server_socket.sendto(b"ERROR: File not found", client_addr)
                print(f"[UDP Server] File '{filename}' not found.")

def run_client(requested_file="sample.txt"):
    time.sleep(0.5)
    print(f"\n[UDP Client] Preparing to request '{requested_file}' from {HOST}:{PORT}")
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client_socket.settimeout(5.0)

    try:
        client_socket.sendto(requested_file.encode("utf-8"), (HOST, PORT))
        print(f"[UDP Client] Sent request datagram for '{requested_file}'")
        data, server_addr = client_socket.recvfrom(4096)
        print(f"[UDP Client] Received response from {server_addr}:")
        print("\n--- Received File Content ---")
        print(data.decode("utf-8").strip())
        print("-----------------------------\n")
    except socket.timeout:
        print("[UDP Client] Request timed out. No response from server.")
    finally:
        client_socket.close()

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
        print("CN LAB - PROGRAM 15: UDP SOCKET CLIENT-SERVER FILE TRANSFER")
        print("USN: 1BM24CS264 | Student: Sharan S | Section: 5J")
        print("=" * 65)
        server_thread = threading.Thread(target=run_server, daemon=True)
        server_thread.start()
        time.sleep(0.5)
        run_client("sample.txt")
        time.sleep(0.5)
        print("[Demo Completed] UDP file transfer session finished.")
