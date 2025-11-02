#!/usr/bin/env python3
# internal use only - recorder helper 
import os, datetime, time

LOG_DIR = "logs"

def current_slot():
    now = datetime.datetime.now()
    slot_min = (now.minute // 5) * 5
    return now.strftime(f"%Y-%m-%d-%H{slot_min:02d}.txt")

def write_line(sender, msg):
    now = datetime.datetime.now()
    ts = now.strftime("%H:%M")
    path = os.path.join(LOG_DIR, current_slot())
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {sender}: {msg}\n")

# example usage (manual test)
if __name__ == "__main__":
    write_line("demoUser", "recorder online")
    time.sleep(1)
    write_line("demoUser", "listening...")
