# Multithreaded Port Scanner

A lightweight TCP port scanner written in Python, developed as a cybersecurity portfolio project to demonstrate networking, socket programming, multithreading, and software development skills.

The project follows an incremental development approach, starting with a basic TCP port scanner and gradually evolving into a multithreaded reconnaissance tool.

## Current Version

**v0.3.0 — Code Refactoring and Exception Handling**

## Features

- IPv4 address validation.
- Interactive scanning menu.
- Single TCP port scanning.
- Custom port range scanning.
- Full TCP port scanning (1–65535).
- Improved input validation and retry mechanisms.
- Fixed TCP socket timeout of one second.
- Automatic socket resource management.
- Basic socket exception handling.
- Graceful interruption using Ctrl+C.
- Execution time measurement.
- Formatted scan summary.
- TCP self-connection detection.
- Modular function-based architecture.
- No external Python dependencies.

## Requirements

- Python 3
- Network connectivity to the target

The project uses Python's standard library modules: `socket`, `sys`, `ipaddress`, and `time`.

## Installation

See the repository's existing installation instructions.

## Usage

The interactive program supports IPv4 addresses only.

## How It Works

The scanner uses a modular architecture to separate input validation, socket operations, result presentation, and program execution.

Socket resources are managed using context managers, while basic exception handling improves program reliability.

Execution time is measured using `time.perf_counter()`, excluding user input and final result presentation.

## TCP Self-Connection Detection

During full localhost scans on Linux, TCP self-connections may result in false-positive open port detection.

The scanner compares local and remote socket endpoints to filter identical endpoints.

## Testing

The scanner has been tested on Fedora Linux using localhost and a Python HTTP server.

The following scenarios have been tested:

- Single open and closed ports.
- Custom port ranges.
- Full TCP port range scanning.
- Scans without open ports.
- IPv4 address validation.
- IPv6 and hostname rejection.
- Menu and port input validation.
- Invalid input retry behaviour.
- Execution time reporting.
- Formatted scan summary.
- Keyboard interruption during input and execution.
- Exit code 130 after user interruption.
- Module import without automatic execution.

## Development Roadmap

- [x] v0.1.0 — Single Port Scanner
- [x] v0.2.0 — Sequential Port Scanner
- [x] v0.3.0 — Code Refactoring and Exception Handling
- [ ] v0.4.0 — Multithreading
- [ ] v0.5.0 — Command Line Interface
- [ ] v1.0.0 — Stable Release

## Known Limitations

- Sequential scanning only.
- IPv4 support only.
- No hostname resolution.
- Fixed socket timeout of one second.
- Connection errors are not counted separately in the scan summary.
- Unexpected open port results require independent verification.
- No service or version detection.

## Educational Purpose

This project was created to develop practical skills in Python programming, TCP/IP networking, reconnaissance, and cybersecurity tool development.

## Disclaimer

This tool is intended for educational purposes and authorized security testing only. Always obtain explicit permission before scanning systems that you do not own.
