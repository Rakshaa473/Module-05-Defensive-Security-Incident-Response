# Module 05 – Defensive Security & Incident Response

## Project Overview

This project demonstrates defensive security monitoring and incident investigation using simulated authentication, firewall and endpoint logs.

The practical work focuses on suspicious login detection, SIEM-style event correlation, IOC analysis and incident response planning.

## Objectives

- Understand defensive security fundamentals.
- Study SIEM and security event monitoring.
- Analyze authentication and firewall logs.
- Detect suspicious login activity.
- Correlate security events from different sources.
- Identify Indicators of Compromise.
- Prepare an incident investigation report.
- Recommend containment, eradication and recovery actions.

## Tools and Technologies

- Python 3
- Ubuntu on WSL
- VS Code
- Linux command line
- Simulated security logs

## Practical Activities

### 1. Security Log Analysis

Created simulated:
- Authentication logs
- Firewall logs
- Endpoint security logs

### 2. SIEM-Style Detection

Developed a Python script to detect repeated failed administrator login attempts followed by a successful login from the same IP.

**Detection result:** One high-priority alert generated.

### 3. Event Correlation

Developed a Python script to combine authentication, firewall and endpoint events into a chronological timeline.

### 4. IOC Analysis

Identified suspicious indicators, including:
- Repeated administrator login failures.
- Successful login following failed attempts.
- Unexpected process creation.
- Privileged command execution.
- Unusual outbound network activity.

### 5. Incident Response Planning

Documented preparation, detection, analysis, containment, eradication, recovery and lessons learned.

## Project Structure

```text
Module05/
├── Lab/
│   ├── detect_incident.py
│   └── correlate_events.py
├── Logs/
│   ├── auth.log
│   ├── firewall.log
│   └── endpoint.log
├── Screenshots/
├── Reports/
│   ├── detection-results.txt
│   └── correlation-results.txt
├── Learning-Notes.md
├── Incident-Investigation.md
├── IOC-Analysis.md
├── Response-Plan.md
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Module05
```

### 2. Run the SIEM-style detection

```bash
python3 Lab/detect_incident.py
```

### 3. Run event correlation

```bash
python3 Lab/correlate_events.py
```

## Key Results

- Detected three failed administrator login attempts followed by successful authentication.
- Generated one high-priority detection alert.
- Correlated authentication, endpoint and firewall events.
- Identified indicators requiring further investigation.
- Prepared an incident response plan.

## Disclaimer

All security events and IP addresses used in this project are simulated for educational purposes. This project does not demonstrate a real system compromise or real attacker infrastructure.