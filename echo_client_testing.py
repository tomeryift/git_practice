import socket
my_sock =socket.socket()
my_sock.connect(('127.0.0.1', 1450))


while True:
    X = input("מה המסר שלך? ")
    my_sock.send(X.encode())
    if X == "quit":
        break
    else:
        data = my_sock.recv(1024)
        print("the server sent", data.decode())
my_sock.close()