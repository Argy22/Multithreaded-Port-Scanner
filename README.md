# Multithreaded Port Scanner

A lightweight TCP port scanner written in Python, developed as a cybersecurity portfolio project to demonstrate networking, socket programming, multithreading, and software development skills.

The project follows an incremental development approach, starting with a basic TCP port scanner and gradually evolving into a multithreaded reconnaissance tool.

## Current Version

**v0.2.0 — Sequential TCP Port Scanner**

## Features

- IPv4 and hostname targeting.
- Interactive scanning menu.
- Single TCP port scanning.
- Custom port range scanning.
- Full TCP port scanning (1–65535).
- Basic numeric input validation.
- TCP socket timeout.
- Open port collection and reporting.
- TCP self-connection detection.
- No external Python dependencies.

## Requirements

- Python 3
- Network connectivity to the target

The project uses Python's built-in `socket` module.

## Installation

```bash
git clone https://github.com/Argy22/Multithreaded-Port-Scanner.git
cd Multithreaded-Port-Scanner
```

## Usage

```bash
python3 scanner.py
```

### Example

```text
Enter your target: localhost
Target's IP is set to localhost

OPTIONS:
1: Target one port
2: Target a range of ports
3: Target all ports

Enter your preference (1 | 2 | 3): 2
Enter target's ports range (e.g. 1-1000): 1-8005

Total ports to scan: 8005
Scanning...
Total open ports: 4
Open ports: [631, 3389, 5355, 8001]
```

## How It Works

The scanner creates an independent TCP socket for each destination port and attempts to establish a connection using `socket.connect_ex()`.

Successful connections are evaluated and valid open ports are stored in a list. Once the scan is complete, the results are displayed.

## TCP Self-Connection Detection

During full localhost scans on Linux, the scanner may establish a TCP connection to itself when the operating system assigns a source endpoint identical to the destination endpoint.

This can result in false-positive open port detection.

The scanner addresses this issue by comparing the local and remote socket endpoints using `getsockname()` and `getpeername()` before recording an open port.

## Testing

The scanner has been tested on Fedora Linux using localhost and a Python HTTP server.

The following scenarios have been tested:

- Single open and closed ports.
- Custom port ranges.
- Full TCP port range scanning.
- Multiple open ports.
- Scans without open ports.
- Numeric input boundary validation.
- TCP self-connection filtering.

## Development Roadmap

- [x] v0.1.0 — Single Port Scanner
- [x] v0.2.0 — Sequential Port Scanner
- [ ] v0.3.0 — Code Refactoring and Exception Handling
- [ ] v0.4.0 — Multithreading
- [ ] v0.5.0 — Command Line Interface
- [ ] v1.0.0 — Stable Release

## Known Limitations

- Sequential scanning only.
- IPv4 support only.
- Fixed socket timeout.
- Limited exception handling.
- No service or version detection.

## Educational Purpose

This project was created to develop practical skills in Python programming, TCP/IP networking, reconnaissance, and cybersecurity tool development.

## Disclaimer

This tool is intended for educational purposes and authorized security testing only. Always obtain explicit permission before scanning systems that you do not own.
