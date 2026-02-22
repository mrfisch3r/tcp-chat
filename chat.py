import socket
import threading

#set host, port determined automatically
HOST = '127.0.0.1'

#function to handle sending messages
def writing_thread(port):

    #create socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:

        #connect to predetermined HOST and passed port
        try:
            sock.connect((HOST, port))
            print(f"Connected to port {port}.")
        except Exception as err:
            print(f"Error connecting to the port {port}: {err}")
            return
        
        #prompt for message, checking for "exit"
        while True:
            message = input("")
            if message.lower() == "exit":
                break
            try:
                sock.sendall(message.encode())
            except Exception as err:
                print(f"Error sending message.")
                break
        print("Closing writing thread...")

#function to connect to client
def connect_client(connection, address):
    try:
        print(f"Connection established with {address}.\n")

        #while data is being sent, keep the port open
        while True:
            data = connection.recv(1024)

            #if no more data
            if not data:
                print("Connection closed by the other user.")
                break
            print(f" {data.decode()}")
    finally:
        connection.close()
        print(f"{address} disconnected.")

#create server socket for listening
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#bind to an available port
server_socket.bind((HOST, 0))
server_socket.listen()

#set port variable
port = server_socket.getsockname()[1]
print(f"Listening on port:  {port}")

#get the port number of the other user and start the writing thread
peer_port = int(input("Enter the port number of the other user: "))
writingThread = threading.Thread(target = writing_thread, args = (peer_port,))
writingThread.start()

#accept incoming connection
connection, address = server_socket.accept()
connect_client(connection, address)

#close the server socket
server_socket.close()