from scapy.all import sniff

def packet_callback(packet):
    print(packet.summary())

print("Starting Packet Sniffer...")
print("Press Ctrl + C to stop.\n")

sniff(prn=packet_callback, store=False)
