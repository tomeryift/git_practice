import socket

client_sock = socket.socket()

try:
    client_sock.connect(('127.0.0.1', 1500))
except Exception as e:
    print(e)
else:
    while True:
        x = input("Enter a msg: ")
        try:
            client_sock.send(x.encode())
            data = client_sock.recv(1024)
        except Exception as e:
            print(e)
            break
        print("The server sent: "  ,data.decode())
        if x == "quit":
            break
client_sock.close()









