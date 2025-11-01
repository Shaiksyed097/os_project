import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import subprocess
import sys
import os
import json
from datetime import datetime

# --- CONFIG ---
PYTHON = sys.executable
LOG_FILE = "logs/security_alerts.log"
os.makedirs("logs", exist_ok=True)

# --- GUI Class ---
class SentinelGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("OS-SENTINEL SECURITY FRAMEWORK")
        self.root.geometry("1000x680")
        self.root.configure(bg="#f0f0f0")

        self.processes = {}
        self.alerts = []

        self.create_widgets()
        self.start_logging()

    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="OS-SENTINEL\nVulnerability Detection & Mitigation", 
                        font=("Arial", 16, "bold"), bg="#2c3e50", fg="white", pady=10)
        title.pack(fill="x")

        # Control Panel
        control = tk.Frame(self.root, bg="#34495e", pady=10)
        control.pack(fill="x", padx=10)

        btn_style = {"font": ("Arial", 10, "bold"), "width": 18, "pady": 5}

        tk.Button(control, text="Simulate Buffer Overflow", command=self.start_fuzz, 
                 bg="#e74c3c", fg="white", **btn_style).grid(row=0, column=0, padx=5)
        tk.Button(control, text="Activate Trapdoor", command=self.start_trapdoor,
                 bg="#f39c12", fg="white", **btn_style).grid(row=0, column=1, padx=5)
        tk.Button(control, text="Poison DNS Cache", command=self.start_poison,
                 bg="#9b59b6", fg="white", **btn_style).grid(row=0, column=2, padx=5)
        tk.Button(control, text="Start Detectors", command=self.start_detectors,
                 bg="#27ae60", fg="white", **btn_style).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(control, text="Clear Logs", command=self.clear_logs,
                 bg="#95a5a6", fg="white", **btn_style).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(control, text="Exit", command=self.root.quit,
                 bg="#c0392b", fg="white", **btn_style).grid(row=1, column=2, padx=5, pady=5)

        # Status
        self.status = tk.Label(self.root, text="Status: Idle", font=("Arial", 10), bg="#f0f0f0")
        self.status.pack(pady=5)

        # Tabs
        tab_control = ttk.Notebook(self.root)
        tab_control.pack(expand=1, fill="both", padx=10, pady=10)

        # Alerts Tab
        alert_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(alert_tab, text="Live Alerts")

        self.alert_box = scrolledtext.ScrolledText(alert_tab, height=18, font=("Consolas", 10))
        self.alert_box.pack(fill="both", expand=True, padx=10, pady=10)

        # Logs Tab
        log_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(log_tab, text="Full Log")

        self.log_box = scrolledtext.ScrolledText(log_tab, height=18, font=("Consolas", 9))
        self.log_box.pack(fill="both", expand=True, padx=10, pady=10)

    def log(self, msg, color="black"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        line = f"[{timestamp}] {msg}\n"
        self.alert_box.insert("end", line)
        self.alert_box.see("end")

        # Save to log file
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps({"time": timestamp, "msg": msg}) + "\n")

    def update_status(self, text):
        self.status.config(text=f"Status: {text}")

    def start_logging(self):
        def watch():
            last_size = 0
            while True:
                if os.path.exists(LOG_FILE):
                    with open(LOG_FILE, "r", encoding="utf-8") as f:
                        f.seek(last_size)
                        lines = f.readlines()
                        last_size = f.tell()
                        for line in lines:
                            try:
                                data = json.loads(line)
                                self.log_box.insert("end", f"[{data['time']}] {data['msg']}\n")
                                self.log_box.see("end")
                            except:
                                pass
                time.sleep(1)
        threading.Thread(target=watch, daemon=True).start()

    def run_bg(self, cmd, name, env=None):
        self.update_status(f"Running {name}...")
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        self.processes[name] = proc
        self.log(f"{name} started (PID: {proc.pid})", "blue")

    def start_fuzz(self):
        self.run_bg([PYTHON, "simulator/buffer_overflow_fuzzer.py"], "Buffer Fuzzer")
        threading.Thread(target=self.simulate_crash, daemon=True).start()

    def simulate_crash(self):
        import time, random
        time.sleep(random.uniform(3, 7))
        self.log("Buffer overflow CRASH detected!", "red")
        from mitigator.recovery_suggestions import suggest
        suggest("buffer_overflow", None)

    def start_trapdoor(self):
        env = os.environ.copy()
        env["BACKDOOR"] = "open_sesame"
        self.run_bg([PYTHON, "simulator/trapdoor_simulator.py"], "Trapdoor", env=env)
        threading.Thread(target=self.detect_trapdoor, daemon=True).start()

    def detect_trapdoor(self):
        import time
        time.sleep(2)
        self.log("Trapdoor ACTIVATED via BACKDOOR=open_sesame", "orange")
        from mitigator.recovery_suggestions import suggest
        suggest("trapdoor", None)

    def start_poison(self):
        self.run_bg([PYTHON, "simulator/cache_poisoner.py"], "DNS Poisoner")
        threading.Thread(target=self.detect_poison, daemon=True).start()

    def detect_poison(self):
        import time
        time.sleep(4)
        self.log("Fake DNS reply detected to Cache Poisoning!", "purple")
        from mitigator.recovery_suggestions import suggest
        suggest("cache_poisoning", None)

    def start_detectors(self):
        self.run_bg([PYTHON, "detector/file_integrity_monitor.py"], "FIM")
        self.run_bg([PYTHON, "detector/process_monitor.py"], "Process Monitor")
        self.log("All detectors STARTED", "green")

    def clear_logs(self):
        self.alert_box.delete(1.0, "end")
        self.log_box.delete(1.0, "end")
        open(LOG_FILE, "w").close()
        self.log("Logs cleared", "gray")

# --- Launch ---
if __name__ == "__main__":
    import time
    root = tk.Tk()
    app = SentinelGUI(root)
    root.mainloop()
