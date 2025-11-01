# simulator/trapdoor_simulator.py
import os
import sys

def activate_trapdoor():
    secret = os.getenv("BACKDOOR")
    if secret == "open_sesame":
        print("[TRAPDOOR ACTIVATED] Shell granted!")
        os.system("/bin/sh")
    else:
        print("Normal program running...")

if __name__ == "__main__":
    activate_trapdoor()