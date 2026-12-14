import socket

server_socket = socket.socket()
server_socket.bind(('127.0.0.1', 1500))
server_socket.listen(1)
(client_socket, client_address)= server_socket.accept()

try:
    while True:
        data = client_socket.recv(1024)
        client_socket.send(data)
        if  data.decode() == "quit":
            break
except Exception as e:
        print("There was an Erro" ,e)
client_socket.close()
server_socket.close()