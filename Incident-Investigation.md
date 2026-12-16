# Module 05 – Security Incident Investigation Report

## 1. Incident Overview

**Incident ID:** INC-2026-001  
**Incident Type:** Suspicious administrator authentication activity  
**Affected Asset:** SERVER01 (simulated)  
**Environment:** Simulated security monitoring lab  
**Status:** Under investigation

## 2. Executive Summary

A simulated security monitoring exercise identified repeated failed administrator login attempts followed by a successful login from the same source IP.

Subsequent endpoint logs recorded unexpected process creation, privileged command execution and unusual outbound network activity.

These events indicate a potential administrator account compromise and require further investigation. The simulated evidence does not independently prove that the account was compromised.

## 3. Incident Timeline

| Time | Event |
|---|---|
| 09:15:12 | First failed admin login |
| 09:15:18 | Second failed admin login |
| 09:15:24 | Third failed admin login |
| 09:16:02 | Successful admin login |
| 09:16:30 | `/tmp/update-check` process created |
| 09:17:10 | Admin executed `/usr/bin/id` |
| 09:17:30 | Firewall allowed outbound TCP connection on port 443 |
| 09:17:45 | Unusual outbound activity alert |
| 09:18:00 | Firewall denied outbound TCP connection on port 4444 |
| 09:19:00 | Security monitoring alert generated |

## 4. Evidence Analysis

### Authentication Evidence

Three failed administrator login attempts originated from `192.0.2.25`, followed by a successful login from the same address.

This pattern may indicate password guessing or unauthorized credential use.

### Endpoint Evidence

A process named `/tmp/update-check` was created shortly after the successful login.

The administrator also executed `/usr/bin/id`, a command that displays user and group identity information.

The process name and location alone do not establish that it is malicious.

### Firewall Evidence

The firewall recorded:
- An allowed TCP connection to port 443.
- A denied TCP connection to port 4444.
- An allowed SSH connection involving `10.0.0.20` and `10.0.0.15`.

The firewall source addresses do not match the suspicious login source. Their relationship to the authentication events remains unverified.

## 5. Potential Impact

If the simulated administrator account had been compromised, potential consequences could include:
- Unauthorized administrative access.
- Exposure of sensitive information.
- Unauthorized system changes.
- Execution of unwanted processes.
- Suspicious outbound communication.

No actual data theft or system damage was demonstrated in this exercise.

## 6. Initial Assessment

**Priority:** High for investigation.

**Assessment:** Suspected administrator account compromise.

**Confidence:** Moderate within the simulated scenario.

Further validation would require process details, account ownership, host identity mapping, network connection records and additional endpoint evidence.

## 7. Conclusion

The simulated investigation identified suspicious authentication activity followed by endpoint events.

Event correlation helped establish a timeline and prioritize further investigation. However, the different source IP addresses in the firewall and authentication logs prevent confidently linking all events to a single source.