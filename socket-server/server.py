import socket

HOST = '0.0.0.0'  # Listen on all network interfaces inside the container
PORT = 65432      # Port to listen on

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("Server is listening...")

    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}")
        while True:
            data = conn.recv(1024).decode()
            if not data:
                break

            try:
                # Expecting numbers separated by a comma, like "4,5"
                a, b = map(int, data.split(','))
                result = a + b
                conn.sendall(str(result).encode())
            except Exception as e:
                conn.sendall(f"Error: {str(e)}".encode())
