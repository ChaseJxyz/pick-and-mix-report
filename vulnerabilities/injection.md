## Injection

### Description

Injection vulnerabilities (such as SQL Injection, OS Command Injection, LDAP Injection, or NoSQL Injection) occur when untrusted user input is concatenated or interpolated directly into an interpreter command or query without proper parameterization or escaping. Successful exploitation can allow attackers to read or modify sensitive database contents, execute arbitrary system commands, or fully compromise the underlying host.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 9.8 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe potential database compromise, remote code execution, or data loss]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List vulnerable endpoints, parameters, and backend interpreters]`
- **Injection Type:** `[TODO: SQLi / Command Injection / NoSQLi / Other]`
- **Summary of Finding:** `[TODO: Describe how unsanitized input reaches the query or command interpreter]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Supply injection payload in target parameter]`
  2. `[TODO: Step 2 — Observe database error, time delay, or extracted/modified data]`
- **Evidence / Screenshots:** `[TODO: Insert safe proof-of-concept request/response and redacted output]`

### Recommendation

#### Remediation

Use parameterized queries (prepared statements) or safe ORM APIs for all database interactions, and avoid passing user-controlled input to shell commands or OS interpreters altogether (preferring safe native APIs with argument arrays). Apply strict allowlist input validation and enforce the principle of least privilege on database and service accounts.

- **Environment-Specific Notes:** `[TODO: Add specific query/API refactoring details]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Monitor database and application logs for SQL syntax errors, anomalous query execution times, unexpected shell-process spawning by web worker processes, and WAF/RASP alerts for SQL, command, or NoSQL injection signatures. Enforce SAST rules forbidding dynamic query string concatenation.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
