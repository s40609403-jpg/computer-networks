import socket
#create a UDP socket
server_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
#BIND server to ip address and port number
server_socket.bind(("127.0.0.1",5000))
print("UDP server is ready...")
while True:
    #recieve message from client
    message,client_address=server_socket.recvfrom(1024)
    print("Message from client: ",message.decode())
    #prepare response
    response="Message recieved by server"
    #send response to the client
    server_socket.sendto(response.encode(),client_address)