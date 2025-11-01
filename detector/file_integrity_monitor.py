# detector/file_integrity_monitor.py
import hashlib
import json
import os
import time
from pathlib import Path

WATCHED_FILES = [
    "vulnerable_app.py",
    "simulator/trapdoor_simulator.py"
]
BASELINE = "baseline.json"

def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()

def create_baseline():
    data = {}
    for f in WATCHED_FILES:
        if Path(f).exists():
            data[f] = file_hash(f)
    with open(BASELINE, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"[FIM] Baseline created: {BASELINE}")

def monitor():
    if not Path(BASELINE).exists():
        create_baseline()
    
    baseline = json.load(open(BASELINE))
    print("[FIM] Monitoring started...")
    
    while True:
        for file in WATCHED_FILES:
            if not Path(file).exists():
                print(f"[ALERT] FILE DELETED: {file}")
                from mitigator.recovery_suggestions import suggest
                suggest("file_deleted", file)
                continue
            
            current = file_hash(file)
            if baseline.get(file) != current:
                print(f"[ALERT] FILE MODIFIED: {file}")
                from mitigator.recovery_suggestions import suggest
                suggest("file_tampered", file)
                baseline[file] = current  # Auto-update
        time.sleep(1)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--baseline":
        create_baseline()
    else:
        monitor()