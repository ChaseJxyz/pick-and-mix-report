## Broken Anti-Automation

### Description

Broken Anti-Automation occurs when an application lacks sufficient protections against automated abuse of legitimate business workflows. Without rate limiting, bot detection, or transaction throttling, attackers can use scripts to perform credential stuffing, brute-force attacks, account enumeration, content scraping, or resource exhaustion against high-value endpoints.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 5.3 (AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe potential operational, financial, or account-takeover impact]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List affected login, registration, OTP, or API endpoints]`
- **Summary of Finding:** `[TODO: Describe the missing rate-limiting or anti-automation control]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Send repeated automated requests to the target endpoint]`
  2. `[TODO: Step 2 — Observe lack of throttling, lockout, or challenge mechanisms]`
- **Evidence / Screenshots:** `[TODO: Insert request rate metrics, logs, or tool output]`

### Remediation

Implement adaptive rate limiting, IP/account-based throttling, and progressive delays or account lockouts on sensitive endpoints (such as authentication, password reset, MFA verification, and transactional APIs). Supplement these controls with anomaly detection and, where appropriate, human-verification challenges for suspicious traffic patterns.

- **Environment-Specific Notes:** `[TODO: Add threshold values and infrastructure/WAF recommendations]`
