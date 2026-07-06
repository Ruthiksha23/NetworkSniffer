"""
CodeAlpha Internship - Cyber Security Task 1
Basic Network Sniffer using Scapy
Author: <Your Name>
"""

from scapy.all import sniff, IP, TCP, UDP, Raw
import datetime

packet_count = 0

def process_packet(packet):
    global packet_count
    packet_count += 1

    if IP in packet:
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        if TCP in packet:
            proto_name, sport, dport = "TCP", packet[TCP].sport, packet[TCP].dport
        elif UDP in packet:
            proto_name, sport, dport = "UDP", packet[UDP].sport, packet[UDP].dport
        else:
            proto_name, sport, dport = "OTHER", "-", "-"

        print(f"[{timestamp}] #{packet_count} {proto_name} | {src_ip}:{sport} -> {dst_ip}:{dport} | Size: {len(packet)} bytes")

        if Raw in packet:
            payload = packet[Raw].load
            try:
                text = payload.decode('utf-8', errors='ignore')
                if text.strip():
                    print(f"    Payload snippet: {text[:60]}")
            except Exception:
                pass


def main():
    print("=" * 60)
    print(" CodeAlpha Cyber Security Internship - Network Sniffer")
    print("=" * 60)
    print("Starting packet capture... Press Ctrl+C to stop.\n")

    try:
        sniff(prn=process_packet, store=False)
    except KeyboardInterrupt:
        print(f"\n\nStopped. Total packets captured: {packet_count}")
    except PermissionError:
        print("\n[!] Permission denied. Run this script as Administrator/root.")


if __name__ == "__main__":
    main()