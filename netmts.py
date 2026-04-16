import socket
import threading
class Server:
    def __init__(self,host="localhost",port=12345):
        self.host = host
        self.port = port
        self.server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        print(f"Server listening on {self.host}:{self.port}...")
    def handle_client (self,client_socket,address):
        print(f"Connected by {address}")
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            print(f"Received: {data.decode()}")
            client_socket.sendall(b"Hello from server!")
        client_socket.close()
    def start(self):
        while True:
            client_socket, address = self.server_socket.accept()
            client_thread = threading.Thread(target=self.handle_client,args=(client_socket,address))
            client_thread.start()
if __name__ == "__main__":
    server = Server()
    server.start() 