from collections import defaultdict

LOG_FILE = "/home/kali/auth.log"
THRESHOLD = 3
failed_attempts = defaultdict(int)

def analyze_log():
    with open(LOG_FILE, "r") as f:
        for line in f:
            if "Failed password" in line:
                parts = line.split()
                ip = parts[12]
                failed_attempts[ip] += 1

    print("\n--- BRUTE FORCE DETECTION REPORT ---\n")
    threats_found = 0

    for ip, count in failed_attempts.items():
        if count >= THRESHOLD:
            print(f"[ALERT] {ip} — {count} failed attempts — BRUTE FORCE DETECTED")
            with open("alert_log.txt", "a") as alert_file:
                 alert_file.write(f"[ALERT] {ip} — {count} failed attempts — BRUTE FORCE DETECTED\n")
            threats_found += 1
        else:
            print(f"[INFO]  {ip} — {count} failed attempts — below threshold")

    print(f"\n--- SCAN COMPLETE: {threats_found} threat(s) detected ---\n")

analyze_log()
