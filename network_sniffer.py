from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
from collections import Counter
import csv

packet_count = 0
protocol_count = Counter()

# Create CSV report
file = open(
    "packet_report.csv",
    "w",
    newline="",
    encoding="utf-8"
)

writer = csv.writer(file)

writer.writerow([
    "Packet No",
    "Time",
    "Source IP",
    "Destination IP",
    "Protocol",
    "Source Port",
    "Destination Port",
    "Packet Size",
    "Payload Size",
    "Payload Preview"
])


def analyze_packet(packet):
    global packet_count

    if IP not in packet:
        return

    packet_count += 1

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst
    packet_size = len(packet)

    # Identify protocol and payload
    if TCP in packet:
        protocol = "TCP"
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport
        payload = bytes(packet[TCP].payload)

    elif UDP in packet:
        protocol = "UDP"
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport
        payload = bytes(packet[UDP].payload)

    elif ICMP in packet:
        protocol = "ICMP"
        source_port = "-"
        destination_port = "-"
        payload = bytes(packet[ICMP].payload)

    else:
        protocol = "OTHER"
        source_port = "-"
        destination_port = "-"
        payload = bytes(packet[IP].payload)

    protocol_count[protocol] += 1

    # Display limited payload preview
    if payload:
        preview = repr(payload[:20])
    else:
        preview = "No application payload"

    current_time = datetime.now().strftime("%H:%M:%S")

    print("\n" + "=" * 45)
    print("       SMART NETWORK TRAFFIC INSPECTOR")
    print("=" * 45)

    print("Packet Number    :", packet_count)
    print("Time             :", current_time)
    print("Source IP        :", source_ip)
    print("Destination IP   :", destination_ip)
    print("Protocol         :", protocol)
    print("Source Port      :", source_port)
    print("Destination Port :", destination_port)
    print("Packet Size      :", packet_size, "bytes")
    print("Payload Size     :", len(payload), "bytes")
    print("Payload Preview  :", preview)

    writer.writerow([
        packet_count,
        current_time,
        source_ip,
        destination_ip,
        protocol,
        source_port,
        destination_port,
        packet_size,
        len(payload),
        preview
    ])

    file.flush()


print("\n==========================================")
print("       SMART NETWORK TRAFFIC INSPECTOR")
print("==========================================")
print("Packet Monitoring Started...")
print("Capturing 20 IP packets.")
print("Use your own authorized network only.\n")

try:
    sniff(
        filter="ip",
        prn=analyze_packet,
        count=20,
        store=False
    )

except PermissionError:
    print("Please run VS Code as Administrator.")

except Exception as error:
    print("Error:", error)

finally:
    file.close()

    print("\n========== PROTOCOL SUMMARY ==========")
    print("Total Packets:", packet_count)

    for protocol, total in protocol_count.items():
        print(protocol, ":", total)

    print("\nCSV Report Saved: packet_report.csv")
    print("Network Analysis Completed!")
    print("=====================================")