# CodeAlpha Network Sniffer

A basic Python-based network packet sniffer built using **Scapy** as part of the CodeAlpha Cyber Security Internship (Task 1).

## Features
- Captures live network packets
- Displays source/destination IP addresses
- Identifies protocol (TCP/UDP)
- Shows source/destination ports
- Extracts and prints readable payload snippets

## Requirements
- Python 3.8+
- Scapy
- Administrator/root privileges (required for raw packet capture)
- Npcap (Windows only) — https://npcap.com

## Installation

\`\`\`bash
git clone https://github.com/<your-username>/CodeAlpha_NetworkSniffer.git
cd CodeAlpha_NetworkSniffer
pip install -r requirements.txt
\`\`\`

## Usage

Windows (run as Administrator):
\`\`\`bash
python sniffer.py
\`\`\`

Linux/Mac:
\`\`\`bash
sudo python3 sniffer.py
\`\`\`

Press `Ctrl+C` to stop capturing.

## Sample Output
\`\`\`
[14:32:01] #1 TCP | 192.168.1.5:52344 -> 142.250.190.14:443 | Size: 66 bytes
[14:32:02] #2 UDP | 192.168.1.5:5353 -> 224.0.0.251:5353 | Size: 100 bytes
\`\`\`

## Disclaimer
This tool is for **educational purposes only**. Only run it on networks you own or have explicit permission to monitor. Unauthorized packet sniffing is illegal.

## Author
<Your Name> — CodeAlpha Cyber Security Intern