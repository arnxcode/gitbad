import socket 

website = input("Enter website name: ")

ip = socket.gethostbyname(website)


print(f"IP address of {website} is: {ip} ")
