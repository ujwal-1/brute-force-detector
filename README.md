# Brute Force Attack Detector

A Python-based threat detection script that analyzes authentication logs, identifies IP addresses with repeated failed login attempts, and flags them as potential brute force attackers. Built on Kali Linux as part of a hands-on cybersecurity learning journey.

---

## What is a Brute Force Attack

A brute force attack is when an attacker repeatedly tries different passwords on a service hoping one works. Every failed attempt gets recorded in the system authentication log. This script reads those logs, counts failures per IP, and automatically flags suspicious IPs that cross a set threshold.

---

## How It Works

- Reads through a system authentication log line by line
- Filters only failed login attempts, ignoring legitimate successful logins
- Counts failed attempts per IP address using a Python dictionary
- Flags any IP that crosses the detection threshold as a potential attacker
- Prints a structured alert report to the terminal
- Saves all alerts permanently to alert_log.txt

---
---

## How to Run

```bash
python3 brute_force_detector.py
```

A sample log file is included as sample_auth.log to test the script without needing a live system.

---

## Tech Stack

- Python 3
- Linux (Kali)

---

## What I Learned

- How brute force attacks appear in real system authentication logs
- How to parse and process log files programmatically in Python
- How detection threshold logic works — the same core concept used in enterprise SIEM tools like Splunk
- How SOC analysts identify and flag malicious IPs from log data

---

> Built on Kali Linux for educational purposes only. All detection is performed against local log files.
