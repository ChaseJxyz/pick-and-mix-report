## Broken Anti-Automation

### Description

Broken Anti-Automation occurs when an application lacks sufficient protections against automated abuse of legitimate business workflows. Without rate limiting, bot detection, or transaction throttling, attackers can use scripts to perform credential stuffing, brute-force attacks, account enumeration, content scraping, or resource exhaustion against high-value endpoints.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 5.3 (AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe potential operational, financial, or account-takeover impact]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List affected login, registration, OTP, or API endpoints]`
- **Summary of Finding:** `[TODO: Describe the missing rate-limiting or anti-automation control]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Send repeated automated requests to the target endpoint]`
  2. `[TODO: Step 2 — Observe lack of throttling, lockout, or challenge mechanisms]`
- **Evidence / Screenshots:** `[TODO: Insert request rate metrics, logs, or tool output]`

### Recommendation

#### Remediation

Implement adaptive rate limiting, IP/account-based throttling, and progressive delays or account lockouts on sensitive endpoints (such as authentication, password reset, MFA verification, and transactional APIs). Supplement these controls with anomaly detection and, where appropriate, human-verification challenges for suspicious traffic patterns.

- **Environment-Specific Notes:** `[TODO: Add threshold values and infrastructure/WAF recommendations]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Track request velocity per IP, session, and account on login, OTP, registration, and transactional endpoints. Alert on headless browser fingerprints, high-frequency error rates, or distributed credential-stuffing spikes via WAF and API gateway telemetry.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
