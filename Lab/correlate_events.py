
from pathlib import Path
from datetime import datetime, timedelta

BASE = Path(__file__).resolve().parent.parent
LOG_DIR = BASE / "Logs"

def read_events(filename, source):
    events = []

    with (LOG_DIR / filename).open(encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            timestamp = datetime.strptime(
                line[:19], "%Y-%m-%d %H:%M:%S"
            )
            events.append((timestamp, source, line))

    return events


events = []
events += read_events("auth.log", "AUTH")
events += read_events("firewall.log", "FIREWALL")
events += read_events("endpoint.log", "ENDPOINT")

events.sort(key=lambda event: event[0])

print("SECURITY EVENT CORRELATION")
print("=" * 65)

for timestamp, source, message in events:
    print(f"{timestamp} [{source}] {message}")

print("\nINCIDENT CORRELATION")
print("=" * 65)

login_time = datetime(2026, 12, 16, 9, 16, 2)
window_end = login_time + timedelta(minutes=5)

print("Primary event: Successful admin login after repeated failures.")

for timestamp, source, message in events:
    if login_time <= timestamp <= window_end:
        if source in ("ENDPOINT", "FIREWALL"):
            print(f"[RELATED TIME WINDOW] {timestamp} [{source}]")
            print(message)

print("\nANALYST NOTES")
print("- Suspicious admin login sequence detected.")
print("- Endpoint events occurred shortly after the login.")
print("- Firewall events occurred within the investigation window.")
print("- Firewall source IP differs from the authentication source.")
print("- Host and network identity correlation requires verification.")
print("\nAssessment: Further investigation recommended.")
