
from pathlib import Path
from collections import defaultdict
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parent.parent
AUTH_LOG = PROJECT_DIR / "Logs" / "auth.log"

failed_attempts = defaultdict(list)
successful_logins = []

with AUTH_LOG.open("r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) < 10 or "login for user" not in line:
            continue

        timestamp = datetime.strptime(
            " ".join(parts[:2]), "%Y-%m-%d %H:%M:%S"
        )

        user = parts[8]
        ip = parts[10]

        if "Failed login" in line:
            failed_attempts[(user, ip)].append(timestamp)

        elif "Successful login" in line:
            successful_logins.append((timestamp, user, ip))

print("SIEM-STYLE INCIDENT DETECTION")
print("=" * 45)

alerts = 0

for login_time, user, ip in successful_logins:
    attempts = failed_attempts.get((user, ip), [])

    recent_failures = [
        attempt for attempt in attempts
        if 0 <= (login_time - attempt).total_seconds() <= 600
    ]

    if len(recent_failures) >= 3:
        alerts += 1
        print("\n[HIGH PRIORITY ALERT]")
        print(f"User: {user}")
        print(f"Source IP: {ip}")
        print(f"Failed attempts: {len(recent_failures)}")
        print(f"Successful login: {login_time}")
        print("Finding: Repeated failed logins followed by success.")

if alerts == 0:
    print("No matching suspicious login sequence detected.")

print("\n" + "=" * 45)
print(f"Total alerts generated: {alerts}")
