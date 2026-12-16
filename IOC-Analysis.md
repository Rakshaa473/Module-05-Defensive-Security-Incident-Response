# Module 05 – Indicators of Compromise (IOC) Analysis

## 1. Introduction

Indicators of Compromise (IOCs) are observable signs that may indicate suspicious or malicious activity within a system or network.

This analysis examines the simulated authentication, firewall and endpoint logs created for Module 05.

## 2. Identified Indicators

### IOC 1 – Repeated Failed Login Attempts

**Indicator:** Multiple failed administrator login attempts.

**Source IP:** 192.0.2.25

**Observed activity:**
- Three failed login attempts.
- Followed by a successful administrator login.
- Attempts occurred within approximately one minute.

**Potential significance:** Could indicate password guessing or unauthorized credential use.

**Priority:** High for investigation.

### IOC 2 – Successful Login After Failed Attempts

**Indicator:** Successful administrator authentication after repeated failures.

**Account:** admin

**Source:** 192.0.2.25

**Time:** 09:16:02

**Potential significance:** May indicate that an unauthorized party obtained valid credentials.

**Priority:** High for investigation.

### IOC 3 – Unexpected Process Creation

**Indicator:** Process created at `/tmp/update-check`.

**Time:** 09:16:30

**Source:** Endpoint log.

**Potential significance:** Unexpected executable activity in a temporary directory should be investigated.

**Priority:** Medium.

**Limitation:** The process name and path alone cannot establish malicious intent.

### IOC 4 – Privileged Command Execution

**Indicator:** Administrator executed `/usr/bin/id`.

**Time:** 09:17:10

**Potential significance:** Could represent post-login system reconnaissance or routine administrative activity.

**Priority:** Medium.

### IOC 5 – Unusual Outbound Network Activity

**Indicator:** Unusual outbound network connection alert.

**Time:** 09:17:45

**Source:** Endpoint log.

**Potential significance:** May indicate unexpected communication from the system.

**Priority:** Medium.

**Limitation:** Destination details and process ownership are not available in the endpoint log.

## 3. Network Indicators

| Indicator | Address | Observation |
|---|---|---|
| Authentication source | 192.0.2.25 | Failed and successful admin logins |
| Firewall destination | 198.51.100.77 | TCP port 443 allowed |
| Firewall destination | 203.0.113.55 | TCP port 4444 denied |
| Internal source | 10.0.0.15 | Firewall traffic |
| Internal source | 10.0.0.20 | Normal-looking login activity |

**Important:** The three external-looking addresses are documentation-only IP ranges. They are included as fictional training data and must not be treated as real attacker infrastructure.

The firewall source address `10.0.0.15` differs from the authentication source `192.0.2.25`. Their relationship has not been established.

## 4. IOC Correlation

The suspicious administrator login was followed by:
1. Unexpected process creation.
2. Privileged command execution.
3. Unusual outbound connection alert.
4. Firewall activity.
5. Security monitoring alert.

This sequence forms a useful investigation timeline, but temporal proximity alone does not prove causation.

## 5. Recommended Investigation

- Review administrator account activity.
- Verify the ownership and purpose of `/tmp/update-check`.
- Collect process execution details.
- Examine authentication and session records.
- Obtain network connection records.
- Correlate endpoint and firewall host identities.
- Verify whether the outbound connections were authorized.

## 6. Conclusion

The simulated logs contain multiple indicators that warrant security investigation, particularly repeated administrator login failures followed by success.

IOC analysis helps analysts identify suspicious patterns, correlate evidence and prioritize response actions.

No actual compromise or malicious infrastructure was confirmed in this educational exercise.