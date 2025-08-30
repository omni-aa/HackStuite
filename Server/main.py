import socket

HOST = "127.0.0.1"
PORT = 8080


server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server_socket.bind((HOST,PORT))

server_socket.listen()

print(f"Listening on{HOST}:{PORT}")

conn, addr = server_socket.accept()
print(f"Connected{addr}")

data = conn.recv(1014)
print(f"Recived:{data.decode()}")

conn.sendall(b"Helo from server")

conn.close()
server_socket.close()