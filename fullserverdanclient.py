import socket

HOST = '127.0.0.1'
PORT = 65437

mode = input("Pilih mode (server/client): ").lower()

# ================== SERVER ==================
if mode == "server":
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

                message = data.decode()
                print(f"[SERVER] Diterima: {message}")

                # kondisi keluar
                if message.lower() == "exit":
                    print("[SERVER] Server dihentikan.")
                    break

                balasan = input("[SERVER] Balas: ")
                conn.sendall(balasan.encode())

                if balasan.lower() == "exit":
                    print("[SERVER] Server dihentikan.")
                    break


# ================== CLIENT ==================
elif mode == "client":
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("[CLIENT] Terhubung ke server.")

        while True:
            message = input("[CLIENT] Kirim: ")
            s.sendall(message.encode())

            if message.lower() == "exit":
                print("[CLIENT] Client keluar.")
                break

            data = s.recv(1024)
            print(f"[CLIENT] Diterima: {data.decode()}")

            if data.decode().lower() == "exit":
                print("[CLIENT] Server menghentikan koneksi.")
                break


# ================== ERROR MODE ==================
else:
    print("Mode tidak valid! Pilih 'server' atau 'client'")