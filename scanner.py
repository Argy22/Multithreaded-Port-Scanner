import socket
import sys
import ipaddress
import time


def get_target():
    while True:
        try:
            g_target = ipaddress.IPv4Address(input("Enter your target: "))
            break
        except ValueError:
            print("Please enter a valid IPv4 address.")
            continue

    return str(g_target)


def get_ports():

    # Display Menu

    print(
        "OPTIONS: \n1: Target one port \n2: Target a range of ports \n3: Target all ports"
    )

    while True:  # Get & validate user's option
        try:
            options = int(input("Enter your preference (1 | 2 | 3): "))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue

        if options < 1 or options > 3:
            print("Invalid option. Please choose 1, 2 or 3.")
            continue
        break

    while True:
        if options == 1:  # Single port selection
            try:
                target_port = int(input("Enter target's port: "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
                continue

            if target_port < 1 or target_port > 65535:
                print("Invalid port number. Please enter a number between 1 and 65535.")
                continue

            else:
                ports_to_scan = [target_port]
                print(f"Port {ports_to_scan[0]} will be scanned.")

                break

        elif options == 2:  # Port range selection
            try:
                start_port, end_port = input(
                    "Enter target's ports range (e.g. 1-1000): "
                ).split("-")

                start_port = int(start_port)
                end_port = int(end_port)
            except ValueError:
                print("Invalid input. Please use the format START-END (e.g. 1-1000).")
                continue

            if start_port < 1 or end_port > 65535 or start_port > end_port:
                print("Invalid port range. Ensure 1 <= start <= end <= 65535.")
                continue

            else:
                ports_to_scan = list(range(start_port, end_port + 1))
                print(f"Total ports to scan: {len(ports_to_scan)}")

                break

        elif options == 3:  # All ports selection
            ports_to_scan = list(range(1, 65536))
            print("All ports will be scanned.")
            break

    return ports_to_scan


def scan_port(target, port):

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(1)  # Set timeout
            result = client.connect_ex((target, port))  # Attempt connection

            is_open = False
            if result == 0 and client.getsockname() != client.getpeername():
                is_open = True
            return is_open

    except socket.gaierror as e:
        print(f"Address resolution error: {e}")

    except TimeoutError as e:
        print(f"Connection timed out: {e}")

    except OSError as e:
        print(f"Socket error: {e}")

    return None


def display_results(target, ports_to_scan, open_ports, elapsed_time):

    print("\n" + "=" * 40)
    print("SCAN SUMMARY".center(40))
    print("=" * 40)

    print(f"Target IP:       {target}")
    print(f"Total ports:     {len(ports_to_scan)}")
    print(f"Open ports:      {len(open_ports)}")

    if open_ports:
        print(f"Open port list:  {open_ports}")
    else:
        print("Open port list:  None")

    print(f"Execution time:  {elapsed_time:.2f} seconds")
    print("=" * 40)


def main():

    target = get_target()
    print(f"Target's IP is set to {target}")

    ports_to_scan = get_ports()

    start_time = time.perf_counter()

    open_ports = []

    print("Scanning...")

    for port in ports_to_scan:
        if scan_port(target, port):
            open_ports.append(port)

    end_time = time.perf_counter()
    elapsed_time = end_time - start_time

    display_results(target, ports_to_scan, open_ports, elapsed_time)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
        sys.exit(130)
