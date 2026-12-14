import socket

client_sock = socket.socket()

try:
    client_sock.connect(('127.0.0.1', 1500))
    while True:
        x = input("Enter a msg: ")
        client_sock.send(x.encode())
        data = client_sock.recv(1024)
        print("The server sent: "  ,data.decode())
        if x == "quit":
            break
except Exception as e:
    print(e)
client_sock.close()









