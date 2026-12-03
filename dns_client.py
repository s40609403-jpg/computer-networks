import socket

#create a tp socket
client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#server ip address and port number
HOST="127.0.0.1"
PORT=7000

#CONNECT TO DNS SERVER
client_socket.connect((HOST,PORT))

#GET DOMAIN NAME FROM USER
domain =input("enter domain name: ")

#send domain name to server
client_socket.send(domain.encode())

#receive ip address from server
ip_address=client_socket.recv(1024).decode()

#display ip address
print("IP address:",ip_address)

#close client connection
client_socket.close()