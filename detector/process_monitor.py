# detector/process_monitor.py
import psutil
import time

SUSPICIOUS_ENVS = ["BACKDOOR", "SECRET", "DEBUG"]

def monitor_processes():
    print("[PROC] Monitoring for trapdoors...")
    while True:
        for proc in psutil.process_iter(['pid', 'name', 'environ']):
            try:
                env = proc.info['environ'] or {}
                for key in SUSPICIOUS_ENVS:
                    if key in env and "sesame" in env[key]:
                        print(f"[ALERT] TRAPDOOR PROCESS: {proc.info['name']} (PID: {proc.info['pid']})")
                        from mitigator.recovery_suggestions import suggest
                        suggest("trapdoor_process", proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        time.sleep(2)

if __name__ == "__main__":
    monitor_processes()