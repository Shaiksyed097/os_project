# simulator/cache_poisoner.py
import os
if os.name == "nt":
    print("[!] WARNING: Raw sockets on Windows require Admin + WinPcap/Npcap")
    print("    Cache poisoning detection will be SIMULATED only.")


import socket
import time
import random

def send_fake_dns():
    # Simulate sending fake DNS reply to localhost
    fake_reply = (
        b'\xAB\xCD\x81\x80\x00\x01\x00\x01\x00\x00\x00\x00'
        b'\x07example\x03com\x00\x00\x01\x00\x01'
        b'\x07example\x03com\x00\x00\x01\x00\x01\x00\x00\x01\x2C\x00\x04'
        b'\x01\x03\x03\x07'  # 1.3.3.7
    )
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.sendto(fake_reply, ("127.0.0.1", 53))
    sock.close()
    print("[CACHE POISON] Sent fake DNS reply: example.com → 1.3.3.7")

def poison_loop():
    print("[+] Starting DNS cache poisoning simulation...")
    for _ in range(20):
        send_fake_dns()
        time.sleep(random.uniform(0.2, 1.0))

if __name__ == "__main__":
    poison_loop()