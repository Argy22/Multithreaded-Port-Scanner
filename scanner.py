import socket

target = "127.0.0.1"
port = 8000

# Create a TCP socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


# Set a timeout

client.settimeout(1)


# Attempt to connect to the target

result = client.connect_ex((target, port))


# Print whether the port is open

if result == 0:
    print(f"[+] Port {port} is open")
else:
    print(f"[-] Connection failed. Error code : {result}")


# Close the socket
client.close()
