# OS-SENTINEL GUI  
**Real-Time OS Vulnerability Detection & Mitigation Framework**

> A **100% Python**, **interactive GUI tool** to **simulate**, **detect**, and **mitigate** critical OS vulnerabilities:  
> - Buffer Overflow  
> - Trapdoor (Backdoor)  
> - DNS Cache Poisoning  

---

## Features

| Feature | Description |
|-------|-----------|
| **Live Attack Simulation** | One-click to trigger real exploits |
| **Real-Time Detection** | FIM, Process, and Network monitoring |
| **Instant Alerts** | Color-coded live log |
| **Mitigation Popups** | Actionable recovery steps |
| **Audit Log** | JSON log file (`logs/security_alerts.log`) |
| **Cross-Platform** | Works on **Windows** (your setup) |
| **No External Tools** | Pure Python + Tkinter |

---

## GUI Preview (Live Demo View)
┌────────────────────────────────────────────────────────────────────┐
│ OS-SENTINEL                                                        │
│ Vulnerability Detection & Mitigation                               │
├────────────────────────────────────────────────────────────────────┤
│ [Simulate Buffer Overflow] [Activate Trapdoor] [Poison DNS Cache]  │
│ [Start Detectors]          [Clear Logs]       [Exit]               │
├────────────────────────────────────────────────────────────────────┤
│ Status: Running Buffer Fuzzer...                                   │
├──────────────┬─────────────────────────────────────────────────────┤
│ Live Alerts  │ [14:22:01] Buffer overflow CRASH detected!          │
│              │ [14:22:03] Trapdoor ACTIVATED via BACKDOOR...       │
│              │ [14:22:07] Fake DNS reply → Cache Poisoning!        │
├──────────────┴─────────────────────────────────────────────────────┤
│ Full Log     │ [14:22:01] {"time": "14:22:01", "msg": "CRASH..."}  │
└────────────────────────────────────────────────────────────────────┘

## Project Structure

OS_SENTINEL_GUI/
│
├── main_gui.py                  ← Main GUI Application
├── vulnerable_app.py            ← Vulnerable target (buffer overflow)
├── README.md                    ← This file
│
├── simulator/
│   ├── buffer_overflow_fuzzer.py
│   ├── trapdoor_simulator.py
│   └── cache_poisoner.py
│
├── detector/
│   ├── file_integrity_monitor.py
│   ├── process_monitor.py
│   └── network_monitor.py
│
├── mitigator/
│   └── recovery_suggestions.py
│
├── logs/
│   └── security_alerts.log      ← Generated after demo
│
└── .venv/                       ← Virtual environment

---

## Setup (Windows - Git Bash)

```bash
# 1. Clone or extract project
cd OS_SENTINEL_GUI

# 2. Create & activate virtual environment
python -m venv .venv
source .venv/Scripts/activate

# 3. Install dependencies
pip install psutil

# 4. Run the GUI
python main_gui.py

Demo Steps (Show to Teacher)

Click Start Detectors → Green status
Click Simulate Buffer Overflow → Red alert + popup
Click Activate Trapdoor → Orange alert + shell warning
Click Poison DNS Cache → Purple alert + DNSSEC tip
Show Full Log tab and logs/security_alerts.log file


All in real time, with visual feedback!


Tech Stack

Component,Technology
GUI,tkinter (built-in)
Detection,"psutil, hashlib, file polling"
Simulation,"subprocess, environment variables"
Logging,JSON + file
Language,Python 3.8+

Security Mitigations Suggested
Attack,Suggested Fix
Buffer Overflow,"Input validation, stack canaries"
Trapdoor,"Kill process, remove env var"
Cache Poisoning,"ipconfig /flushdns, DNSSEC"

License
MIT License - Free to use, modify, and distribute.

AttackSuggested FixBuffer OverflowInput validation, stack canariesTrapdoorKill process, remove env varCache Poisoningipconfig /flushdns, DNSSEC