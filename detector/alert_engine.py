# detector/alert_engine.py
import json
import time
from datetime import datetime

LOG_FILE = "security_alerts.log"

def log_alert(source, message, details=None):
    alert = {
        "timestamp": datetime.now().isoformat(),
        "source": source,
        "message": message,
        "details": details or {}
    }
    print(f"[{alert['timestamp']}] [{source}] {message}")
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(alert) + "\n")

# Export for other modules
__all__ = ['log_alert']