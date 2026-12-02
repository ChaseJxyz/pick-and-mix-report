## Observability Failures

### Description

Observability Failures (Insufficient Logging and Monitoring) occur when security-relevant events—such as failed logins, privilege escalations, access control failures, or high-value transactions—are not adequately logged, protected against tampering, or monitored with timely alerting. Without effective visibility, attackers can probe, persist, and exfiltrate data for extended periods before detection.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 5.3 (AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe delayed incident detection and forensic investigation gaps]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List applications, APIs, or infrastructure lacking audit logs]`
- **Summary of Finding:** `[TODO: Describe missing audit trails, unmonitored events, or log integrity gaps]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Perform security-sensitive actions during testing]`
  2. `[TODO: Step 2 — Verify absence of audit log entries or SOC/SIEM alerts]`
- **Evidence / Screenshots:** `[TODO: Document timestamps of simulated attacks and missing log entries]`

### Recommendation

#### Remediation

Log all authentication attempts, authorization failures, administrative actions, and input validation anomalies in a structured format containing timestamps, source IP, user identity, and action outcome—while excluding sensitive secrets or credentials. Forward logs to a centralized, tamper-resistant SIEM and configure automated alerting and incident response playbooks for suspicious patterns.

- **Environment-Specific Notes:** `[TODO: Add SIEM integration, retention policy, and alert threshold details]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Verify log pipeline health with heartbeat checks, alert on dropped log events, disabled audit policies, or log-tampering attempts, and run periodic detection-engineering tests (purple-team exercises) to confirm alerts fire as expected.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
