# Module 05 – Security Incident Response Plan

## 1. Objective

This document defines the recommended actions for responding to the simulated suspicious administrator login incident identified during Module 05.

The goal is to investigate the activity, limit potential damage, remove confirmed threats and restore secure operations.

## 2. Incident Summary

**Incident ID:** INC-2026-001  
**Incident Type:** Suspicious administrator authentication  
**Affected Asset:** SERVER01 (simulated)  
**Priority:** High for investigation  
**Status:** Investigation and response planning

## 3. Preparation

Before an incident occurs, organizations should:

- Maintain an inventory of systems and accounts.
- Enable centralized security logging.
- Establish incident response responsibilities.
- Maintain tested backups.
- Configure endpoint and network monitoring.
- Define communication and escalation procedures.
- Preserve evidence securely.

## 4. Detection and Analysis

### Detection

The simulated SIEM-style detection identified:

- Three failed administrator login attempts.
- A successful login from the same source IP.
- Unexpected process creation.
- Privileged command execution.
- Unusual outbound network activity.

### Analysis

The event correlation script established a timeline across authentication, endpoint and firewall logs.

The source IP in the firewall records differs from the authentication source. Further host and network identity verification is necessary.

### Recommended Actions

- Review administrator authentication records.
- Verify whether the login was authorized.
- Investigate the process `/tmp/update-check`.
- Review privileged command execution.
- Examine outbound network connection details.
- Preserve relevant logs and evidence.

## 5. Containment

If a real compromise is confirmed:

- Temporarily disable or restrict the affected administrator account.
- Revoke active sessions and credentials where appropriate.
- Isolate confirmed affected endpoints from the network.
- Apply firewall restrictions to verified malicious indicators.
- Preserve forensic evidence before making destructive changes.

**Important:** The IP addresses in this lab are fictional documentation addresses. Do not block or investigate them as real attacker infrastructure.

## 6. Eradication

After confirming the threat:

- Remove verified malicious files and unauthorized accounts.
- Identify and close the exploited security weakness.
- Reset compromised credentials.
- Remove unauthorized persistence mechanisms.
- Verify system integrity.
- Patch affected software and configurations.

Do not delete suspicious files before evidence has been preserved and reviewed.

## 7. Recovery

Restore normal operations securely by:

- Restoring affected systems from trusted backups when required