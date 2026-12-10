# Multithreaded Port Scanner

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Version](https://img.shields.io/badge/Version-0.1.0-orange)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

## Overview

A lightweight TCP port scanner written in Python, designed to identify open ports on a target host.

This project is being developed incrementally to explore network programming, TCP sockets, reconnaissance techniques, and multithreading in the context of cybersecurity and penetration testing.

## Current Features

- TCP port scanning using Python sockets.
- Configurable target IP address and port through source code.
- Connection timeout handling.
- Open port detection.
- Connection error reporting.
- No external dependencies.

## Requirements

- Python 3.x
- Linux, Windows, or macOS

## Usage

Configure the target IP address and port inside `scanner.py`:

```python
target = "127.0.0.1"
port = 8000
```

Run the scanner:

```bash
python3 scanner.py
```

## Example Output

Successful connection:

```text
[+] Port 8000 is open
```

Failed connection:

```text
[-] Connection failed. Error code : 111
```

Error codes may vary depending on the operating system.

## Local Testing

Start a local HTTP server:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Open a second terminal and execute the scanner.

The scanner has been successfully tested on Fedora Linux.

| Test Case | Result |
|---|---|
| Port 8000 — Open | PASS |
| Port 8000 — Closed | PASS |
| Port 8001 — Open | PASS |
| Port 8001 — Closed | PASS |

## Development Roadmap

- [x] **v0.1** — Single Port Scanner
- [ ] **v0.2** — Sequential Port Scanning
- [ ] **v0.3** — Functions, Exception Handling and Execution Time
- [ ] **v0.4** — Multithreaded Port Scanning
- [ ] **v0.5** — Command-Line Interface
- [ ] **v1.0** — Result Export, Testing and Documentation

## Technologies

- Python
- Socket Programming
- TCP/IP Networking
- Git

## Learning Objectives

- Understand TCP connections and network sockets.
- Develop practical Python programming skills.
- Understand port scanning and network reconnaissance.
- Implement concurrent network operations.
- Develop a structured cybersecurity tool from scratch.

## Disclaimer

This project is intended for educational purposes and authorized security testing only.

Only scan systems that you own or have explicit permission to test. The author is not responsible for unauthorized use of this tool.
