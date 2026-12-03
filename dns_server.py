import socket

#create aTCP socket
server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#server ip address and port number
HOST="127.0.0.1"
PORT=7000

#BIND SOCKET TO THE ADDRESS
server_socket.bind((HOST,PORT))

#LISTEN FOR CLIENT CONNECTIONS
server_socket.listen(5)
print("DNS server is running...")
print("waiting for client connection...")

while True:
    #Accept client connection
    client_socket,address=server_socket.accept()
    print("Connected to:",address)

    #receive domain name from the client
    domain=client_socket.recv(1024).decode()

    print("recieved domain:",domain)
    try:
        #resolve domain name into ip address
        ip_address=socket.gethostbyname(domain)
    except socket.gaierror:
        ip_address="Domain name not found"

    #send ip address to the client
    client_socket.send(ip_address.encode())

    print("ip address",ip_address)
    #
    # close client connection
    client_socket.close()    