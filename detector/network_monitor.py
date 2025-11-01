# detector/network_monitor.py
import socket
import struct
import time

def is_dns_reply(packet):
    if len(packet) < 12: return False
    flags = struct.unpack('!H', packet[2:4])[0]
    return (flags & 0x8000) != 0  # QR bit set

def monitor_dns():
    print("[NET] Sniffing for DNS cache poisoning...")
    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_UDP)
    sock.bind(("127.0.0.1", 0))
    suspicious_ips = {"1.3.3.7"}
    
    while True:
        packet, _ = sock.recvfrom(65535)
        ip_header = packet[0:20]
        iph = struct.unpack('!BBHHHBBH4s4s', ip_header)
        version_ihl = iph[0]
        ihl = version_ihl & 0xF
        iph_length = ihl * 4
        udp_header = packet[iph_length:iph_length+8]
        
        try:
            source_port, dest_port = struct.unpack('!HH', udp_header[:4])
            if dest_port == 53 or source_port == 53:
                dns_data = packet[iph_length+8:]
                if b'example.com' in dns_data and any(ip in dns_data for ip in suspicious_ips):
                    print(f"[ALERT] DNS CACHE POISONING DETECTED: fake reply for example.com")
                    from mitigator.recovery_suggestions import suggest
                    suggest("cache_poisoning", None)
        except:
            pass
        time.sleep(0.01)

if __name__ == "__main__":
    try:
        monitor_dns()
    except PermissionError:
        print("[!] Run with sudo for raw sockets")