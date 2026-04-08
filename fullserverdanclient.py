import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

# ===== SERVER =====
def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT}...")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")

            while True:
                data = conn.recv(1024)
                if not data:
                    break

                pesan = data.decode()
                print(f"[SERVER] Diterima: {pesan}")

                if pesan.lower() == "exit":
                    print("[SERVER] Client keluar")
                    break

                conn.sendall(b"Pesan diterima dari server!")

        print("[SERVER] Server berhenti")


# ===== CLIENT =====
def run_client():
    time.sleep(1)  # tunggu server siap

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        while True:
            pesan = input("[CLIENT] Masukkan pesan: ")

            s.sendall(pesan.encode())

            if pesan.lower() == "exit":
                print("[CLIENT] Keluar...")
                break

            data = s.recv(1024)
            print("[CLIENT] Diterima:", data.decode())

    print("[CLIENT] Koneksi ditutup")


# ===== MAIN =====
if __name__ == "__main__":
    # jalankan server di thread
    server_thread = threading.Thread(target=run_server)
    server_thread.start()

    # jalankan client
    run_client()