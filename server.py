from socket import *

# UDP Server
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM) # Create UDP Socket
serverSocket.bind(('', serverPort)) # Bind socket to local port number 12000
print("The chatroom running. Waiting for friends....\n")

clientsOn = set()

# Enters enternal Loop
try: 
    while True:
        try:
            message, clientAddress = serverSocket.recvfrom(2048) # Read UDP socket into message, gets clients address
        except ConnectionResetError:
            continue
        # modifiedMessage = message.decode().upper() # Transforms translation to upper case
        
        clientsOn.add(clientAddress) # Adds all clients connected to a list

        text = message.decode() # Gets text from a client
        print(f"{clientAddress}: {message}\n") # Prints Client and the text to all Clients on terminal
        
        clientsOff = []
        for client in clientsOn:
            try:
                if client != clientAddress:
                    serverSocket.sendto(text.encode(), client) # Send upper case string back to this client
            except Exception:
                clientsOff.append(client)

        for loggedOutUser in clientsOff:
            clientsOn.remove(loggedOutUser)
            print(f"{loggedOutUser} has desconnected")


except KeyboardInterrupt:
    print("Shutting down server!")
    serverSocket.close()