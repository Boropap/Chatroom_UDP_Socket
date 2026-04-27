from socket import *
import threading

def sendingMessage(serverName, serverPort, clientSocket):

    message = "AutomaticMessage" # Get user keyboard input
    while message.lower() != "bye chatroom":

        try:
            message = input() # Get user keyboard input 
            clientSocket.sendto(message.encode(), (serverName, serverPort)) # Attach server name, port to message, send into Socket
        except:
            print("One error has ocurred.")
            clientSocket.close() # Close Socket
            exit()
    
    clientSocket.close() # Close Socket
    exit()

def listeningMessage(clientSocket):
    while True:
        try:
            text, serverAddress = clientSocket.recvfrom(2048) # Ready reply character from socket into string
            print(f"{serverAddress}: {text.decode()}") # Print out received string
        except OSError:
            break

# UDP client
serverName = '127.0.0.1'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM) # Create UDP Socket

listeningThread = threading.Thread(target= listeningMessage, args=(clientSocket,), daemon=True)

joinMessage = "User has Joined!"
clientSocket.sendto(joinMessage.encode(), (serverName, serverPort))
listeningThread.start()


sendingMessage(serverName, serverPort, clientSocket)
    
