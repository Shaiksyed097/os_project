# Security Vulnerability Detection Framework

**A Python-based educational framework to simulate, detect, and mitigate operating-system level vulnerabilities (buffer overflows, trapdoors, cache poisoning), with real-time alerts, logs, and recovery suggestions.**

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Repository Structure](#repository-structure)
4. [Requirements](#requirements)
5. [Installation](#installation)
6. [Configuration (`baseline.json`)](#configuration-baselinejson)
7. [How to Run (Examples)](#how-to-run-examples)
8. [Module Details](#module-details)
9. [Logs & Alert Format](#logs--alert-format)
10. [Security & Safety Notice](#security--safety-notice)
11. [Contributing](#contributing)
12. [Future Work](#future-work)
13. [License & Contact](#license--contact)

---

## Project Overview

This project is a safe, local framework for learning about OS-level vulnerabilities and detection techniques. It simulates attacks (in a controlled manner), monitors file/process/network integrity, generates alerts, logs incidents for forensics, and suggests mitigation/recovery actions.

> **Intended use:** educational, research, and demonstration in isolated/test environments only. Do **NOT** deploy attack scripts on production systems or networks you do not own.

---

## Features

* Real-time monitoring of processes, files, and network connections.
* Attack simulators for: buffer overflow fuzzing, cache poisoning mimic, and trapdoor/backdoor simulation.
* Alert engine that records events to `logs/security_alerts.log` and can print console alerts.
* Simple GUI/console interface (`main_gui.py`) to view system health and trigger simulations.
* Mitigator module that suggests recovery steps (quarantine, patching, process termination).
* `vulnerable_app.py` — deliberately vulnerable sample app to test detectors safely.

---

## Repository Structure

```
Security-Vulnerability-Detection-Framework/
├─ detector/
│  ├─ alert_engine.py
│  ├─ file_integrity_monitor.py
│  ├─ network_monitor.py
│  └─ process_monitor.py
├─ simulator/
│  ├─ buffer_overflow_fuzzer.py
│  ├─ cache_poisoner.py
│  └─ trapdoor_simulator.py
├─ mitigator/
│  └─ recovery_suggestions.py
├─ logs/
│  └─ security_alerts.log
├─ baseline.json
├─ vulnerable_app.py
├─ main_gui.py
├─ run_demo.py
├─ requirements.txt
└─ README.md
```

---

## Requirements

* Python 3.10+ (3.12 recommended)
* Virtual environment (recommended)

**Python libraries** (also available in `requirements.txt`):

* psutil
* scapy (or use plain `socket` if scapy is unavailable)
* tqdm (optional, for progress)
* tkinter (for GUI; usually bundled with Python on many platforms)

---

## Installation

1. Clone the repo:

```bash
git clone https://github.com/Shaiksyed097/os_project.git
cd os_project
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. (Optional) If `scapy` requires special privileges to sniff packets, run scripts that use it with proper privileges on your test machine.

---

## Configuration (`baseline.json`)

`baseline.json` stores baseline system metrics and file hashes used by file integrity monitoring. Example snippet:

```json
{
  "files": {
    "vulnerable_app.py": "<sha256-hash>"
  },
  "processes": {
    "trusted_list": ["python", "ssh", "systemd"]
  },
  "network": {
    "allowed_ports": [22, 80, 443]
  }
}
```

Update `baseline.json` when you install or intentionally change trusted files.

---

## How to Run (Examples)

**Run full demo (integrates simulator + detector + mitigator):**

```bash
python run_demo.py
```

**Run detectors only:**

```bash
python -m detector.file_integrity_monitor
python -m detector.process_monitor
python -m detector.network_monitor
```

**Run simulator (example):**

```bash
python simulator/buffer_overflow_fuzzer.py
```

**Run GUI (if implemented):**

```bash
python main_gui.py
```

**Check logs:**

```
less logs/security_alerts.log
# or open with any text editor
```

---

## Module Details

### `detector/`

* `alert_engine.py` — central alert dispatcher; formats alerts, writes to logs, and can raise GUI notifications.
* `file_integrity_monitor.py` — computes SHA-256 hashes of monitored files and compares against `baseline.json`.
* `network_monitor.py` — inspects open connections and (optionally) parses packets to detect anomalies.
* `process_monitor.py` — watches active processes, flags unexpected parent/child relationships or high resource usage.

### `simulator/`

* `buffer_overflow_fuzzer.py` — safe fuzzing harness that targets `vulnerable_app.py`; does not exploit real services.
* `cache_poisoner.py` — simulates cache manipulation scenarios (e.g., DNS-like cache entries) in-memory for detection tests.
* `trapdoor_simulator.py` — creates a controlled backdoor process on the local machine to test process-monitor detection.

### `mitigator/`

* `recovery_suggestions.py` — maps alert types to recommended actions (isolate service, restore from baseline, apply patches, notify admin).

---

## Logs & Alert Format

Alerts are written to `logs/security_alerts.log` in JSON-lines (one JSON object per line) for easy parsing:

```json
{"timestamp": "2025-11-02T00:00:00Z", "type": "FILE_INTEGRITY", "file": "vulnerable_app.py", "details": "hash mismatch", "severity": "HIGH"}
```

Use log parsers or a simple script to ingest these alerts into visualization tools.

---

## Security & Safety Notice

* **Do not** run simulator scripts against production systems or third-party networks.
* Always run this project in an isolated lab (VM, container, or isolated host).
* Some tools (packet sniffers) may require elevated privileges — use them responsibly.

---

## Contributing

Contributions are welcome. Recommended workflow:

1. Fork the repository
2. Create a feature branch
3. Add tests (if applicable)
4. Open a pull request with a clear description

Please follow responsible disclosure if adding real-world exploit code — keep repository safe and educational.

---

## Future Work

* Integrate ML-based anomaly detection for more accurate alerts.
* Add Flask/React dashboard for live visualization and history.
* Integrate with external SIEMs (Splunk/ELK stack) for enterprise workflows.
* Extend simulators to safely model web vulnerabilities.

