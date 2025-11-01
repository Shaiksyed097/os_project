import tkinter.messagebox as msgbox

def suggest(event, data):
    messages = {
        "buffer_overflow": [
            "Buffer Overflow Detected!",
            "• Restore vulnerable_app.py from backup",
            "• Add input validation (< 64 bytes)",
            "• Enable stack protection"
        ],
        "trapdoor": [
            "Trapdoor Activated!",
            "• Kill process immediately",
            "• Remove BACKDOOR environment variable",
            "• Audit source code"
        ],
        "cache_poisoning": [
            "DNS Cache Poisoning!",
            "• Run: ipconfig /flushdns",
            "• Enable DNSSEC",
            "• Use Cloudflare 1.1.1.1"
        ]
    }
    if event in messages:
        title, *lines = messages[event]
        text = "\n".join(lines)
        msgbox.showwarning(title, text)