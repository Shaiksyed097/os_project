# run_demo.py (WINDOWS VERSION)
import subprocess
import threading
import time
import os
import sys

def run_cmd(cmd, name):
    print(f"[START] {name}")
    subprocess.run(cmd, shell=True)

print("OS-SENTINEL FRAMEWORK – FULL PYTHON DEMO")
print("="*60)

# 1. Create baseline
print("[1] Creating file integrity baseline...")
subprocess.run([sys.executable, "detector/file_integrity_monitor.py", "--baseline"])

# 2. Start detectors in background
threads = []

def start_fim():
    subprocess.Popen([sys.executable, "detector/file_integrity_monitor.py"])

def start_procmon():
    subprocess.Popen([sys.executable, "detector/process_monitor.py"])

t1 = threading.Thread(target=start_fim, daemon=True)
t2 = threading.Thread(target=start_procmon, daemon=True)

t1.start()
t2.start()
threads.extend([t1, t2])

time.sleep(3)

# 3. Simulate attacks
print("\n[ATTACK] Buffer Overflow Fuzzing...")
fuzz_proc = subprocess.Popen([
    sys.executable, "simulator/buffer_overflow_fuzzer.py"
])
time.sleep(5)
fuzz_proc.terminate()

print("\n[ATTACK] Trapdoor Activation...")
env = os.environ.copy()
env["BACKDOOR"] = "open_sesame"
subprocess.Popen([sys.executable, "simulator/trapdoor_simulator.py"], env=env)

print("\n[ATTACK] Cache Poisoning...")
poison_proc = subprocess.Popen([sys.executable, "simulator/cache_poisoner.py"])
time.sleep(6)
poison_proc.terminate()

# Let it run
time.sleep(8)
print("\nDemo complete! Check security_alerts.log")