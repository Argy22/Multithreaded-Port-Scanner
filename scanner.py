import socket

target_ip = input("Enter your target: ")

print(f"Target's IP is set to {target_ip}")


print(
    "OPTIONS: \n1: Target one port \n2: Target a range of ports \n3: Target all ports"
)

options = int(input("Enter your preference (1 | 2 | 3): "))

if options < 1 or options > 3:
    print("Invalid option.")
    exit()

else:
    if options == 1:  # Single port selection
        target_port = int(input("Enter target's port: "))

        if target_port < 1 or target_port > 65535:
            print("Invalid port number.")
            exit()

        else:
            ports_to_scan = [target_port]
            print(f"Port {ports_to_scan[0]} will be scanned.")

    elif options == 2:  # Port range selection
        start_port, end_port = input(
            "Enter target's ports range (e.g. 1-1000): "
        ).split("-")

        start_port = int(start_port)
        end_port = int(end_port)

        if start_port < 1 or end_port > 65535 or start_port > end_port:
            print("Invalid port number.")
            exit()

        else:
            ports_to_scan = list(range(start_port, end_port + 1))
            print(f"Total ports to scan: {len(ports_to_scan)}")

    elif options == 3:  # All ports selection
        ports_to_scan = list(range(1, 65536))
        print(f"All ports will be scanned.")


# Attempt to connect to the target
print("Scanning...")

open_ports = []

for port in ports_to_scan:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(1)
    result = client.connect_ex((target_ip, port))

    if result == 0:
        if client.getsockname() != client.getpeername():
            open_ports.append(port)
    client.close()

print(f"Total open ports: {len(open_ports)}")
print(f"Open ports: {open_ports}")
