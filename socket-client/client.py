import socket
import time

SERVER_IP = 'socket-server'  # Will resolve to service name later when connecting containers
PORT = 65432

time.sleep(5)  # Wait for server to be ready

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((SERVER_IP, PORT))
    print("Connected to server")

    message = "4,5"  # Send two numbers as a string
    s.sendall(message.encode())

    data = s.recv(1024)
    print(f"Received from server: {data.decode()}")
