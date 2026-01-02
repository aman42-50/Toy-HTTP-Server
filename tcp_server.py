import socket


class TCPServer:
    def __init__(self, host="127.0.0.1", port=8888) -> None:
        self.host = host
        self.port = port

    def start(self):
        # create a socket object
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # bind the socket object to the address and port
        sock.bind((self.host, self.port))
        # start listening for connections
        sock.listen(5)
        print("Listening at", sock.getsockname())

        while True:
            # accept any new connection
            connection, client_address = sock.accept()
            # read the data sent by the client
            data = connection.recv(1024)
            print(f"Received data from {client_address}: {data}")

            response = self.handle_request(data)

            connection.sendall(response)

            # close the connection
            connection.close()

    def handle_request(self, data):
        # send back the data to client
        print("Sending data back to the client")
        return data


if __name__ == "__main__":
    server = TCPServer()
    server.start()
