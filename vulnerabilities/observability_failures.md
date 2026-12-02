## Observability Failures

### Description

Observability Failures (Insufficient Logging and Monitoring) occur when security-relevant events—such as failed logins, privilege escalations, access control failures, or high-value transactions—are not adequately logged, protected against tampering, or monitored with timely alerting. Without effective visibility, attackers can probe, persist, and exfiltrate data for extended periods before detection.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 5.3 (AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe delayed incident detection and forensic investigation gaps]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List applications, APIs, or infrastructure lacking audit logs]`
- **Summary of Finding:** `[TODO: Describe missing audit trails, unmonitored events, or log integrity gaps]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Perform security-sensitive actions during testing]`
  2. `[TODO: Step 2 — Verify absence of audit log entries or SOC/SIEM alerts]`
- **Evidence / Screenshots:** `[TODO: Document timestamps of simulated attacks and missing log entries]`

### Remediation

Log all authentication attempts, authorization failures, administrative actions, and input validation anomalies in a structured format containing timestamps, source IP, user identity, and action outcome—while excluding sensitive secrets or credentials. Forward logs to a centralized, tamper-resistant SIEM and configure automated alerting and incident response playbooks for suspicious patterns.

- **Environment-Specific Notes:** `[TODO: Add SIEM integration, retention policy, and alert threshold details]`
