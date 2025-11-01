# simulator/buffer_overflow_fuzzer.py
import subprocess
import random
import string
import os

# simulator/buffer_overflow_fuzzer.py
TARGET = "../vulnerable_app.py"  # This is correct if fuzzer is in simulator/
def generate_payload(min_size=50, max_size=500):
    size = random.randint(min_size, max_size)
    return ''.join(random.choices(string.ascii_letters + string.digits + '\x00', k=size))

def fuzz(iterations=500):
    print("[+] Starting buffer overflow simulation...")
    for i in range(iterations):
        payload = generate_payload()
        try:
            result = subprocess.run(
                ['python3', TARGET],
                input=payload.encode(),
                capture_output=True,
                timeout=1
            )
        except subprocess.TimeoutExpired:
            print(f"[CRASH] Iteration {i}: Timeout → Buffer overflow likely!")
            open(f"crash_{i}.bin", "w").write(payload)
        except Exception as e:
            print(f"[CRASH] Iteration {i}: {e}")
            open(f"crash_{i}.bin", "w").write(payload)

if __name__ == "__main__":
    fuzz()