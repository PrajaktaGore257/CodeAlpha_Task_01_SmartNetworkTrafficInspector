# Smart Network Traffic Inspector

### CodeAlpha Cyber Security Internship – Task 1

---

## Project Overview

Smart Network Traffic Inspector is a Python-based network monitoring tool developed as part of the CodeAlpha Cyber Security Internship.

This project captures network packets and analyzes important packet details such as source IP, destination IP, protocol, port numbers, packet size and payload information. It also generates a CSV report containing captured packet information.

## Features

- Captures 20 IP packets.
- Identifies TCP, UDP, ICMP and other protocols.
- Displays source and destination IP addresses.
- Displays source and destination port numbers.
- Calculates packet size and payload size.
- Displays a limited payload preview.
- Provides protocol-wise packet count.
- Automatically generates a CSV report.

## Technologies Used

- Python
- Scapy
- CSV Module
- DateTime Module
- Collections Module
- Npcap

## Requirements

- Python 3.x
- Scapy Library
- Npcap (Windows)
- Visual Studio Code

## Installation

Install the Scapy library using the following command:

```bash
pip install scapy
```

Install Npcap on Windows with WinPcap API-compatible mode enabled.

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the following command:

```bash
python network_sniffer.py
```

4. The program starts capturing 20 IP packets.
5. Packet details are displayed in the terminal.
6. After capturing packets, the protocol summary is displayed.
7. A CSV report named `packet_report.csv` is generated automatically.

## Output Details

The program displays the following information:

| Field | Description |
|---|---|
| Packet Number | Packet sequence number |
| Time | Packet processing time |
| Source IP | Sender IP address |
| Destination IP | Receiver IP address |
| Protocol | TCP, UDP, ICMP or OTHER |
| Source Port | Sender port number |
| Destination Port | Receiver port number |
| Packet Size | Total packet size in bytes |
| Payload Size | Payload data size in bytes |
| Payload Preview | Limited payload information |

## Project Structure

```text
CodeAlpha_BasicNetworkSniffer/
│
├── network_sniffer.py
├── packet_report.csv
├── README.md
│
└── Screenshots/
    ├── Packet_Details.png
    ├── Protocol_Summary.png
    └── CSV_Report.png
```

## Protocol Analysis

The program identifies the following network protocols:

- **TCP:** Transmission Control Protocol.
- **UDP:** User Datagram Protocol.
- **ICMP:** Internet Control Message Protocol.
- **OTHER:** Other IP protocols.

The program also displays the total number of captured packets and protocol-wise packet counts.

## Learning Outcomes

- Understanding network packet capturing.
- Learning basic network protocols.
- Understanding source and destination IP addresses.
- Analyzing packet size and payload information.
- Understanding basic network traffic monitoring.
- Generating CSV reports using Python.

## Conclusion

Smart Network Traffic Inspector demonstrates how Python and Scapy can be used to capture and analyze network traffic. It helps in understanding packet structure, network communication and different protocols while generating a CSV report for further analysis.

## Security Note

This project is developed for educational purposes only. Capture network traffic only on your own network or on networks where you have permission.

---

**Project Name:** Smart Network Traffic Inspector

**Internship:** CodeAlpha Cyber Security Internship

**Task:** Task 1 – Basic Network Sniffer