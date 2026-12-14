import socket

server_socket = socket.socket()
server_socket.bind(('127.0.0.1', 1500))
server_socket.listen(1)
(client_socket, client_address)= server_socket.accept()

while True:
    try:
        data = client_socket.recv(1024)
        client_socket.send(data)
    except Exception as e:
        print("There was an Erro" ,e)
        break
    else:
        if data.decode() == "quit":
            break

client_socket.close()
server_socket.close()