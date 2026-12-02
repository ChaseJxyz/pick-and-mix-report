## Injection

### Description

Injection vulnerabilities (such as SQL Injection, OS Command Injection, LDAP Injection, or NoSQL Injection) occur when untrusted user input is concatenated or interpolated directly into an interpreter command or query without proper parameterization or escaping. Successful exploitation can allow attackers to read or modify sensitive database contents, execute arbitrary system commands, or fully compromise the underlying host.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 9.8 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe potential database compromise, remote code execution, or data loss]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List vulnerable endpoints, parameters, and backend interpreters]`
- **Injection Type:** `[TODO: SQLi / Command Injection / NoSQLi / Other]`
- **Summary of Finding:** `[TODO: Describe how unsanitized input reaches the query or command interpreter]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Supply injection payload in target parameter]`
  2. `[TODO: Step 2 — Observe database error, time delay, or extracted/modified data]`
- **Evidence / Screenshots:** `[TODO: Insert safe proof-of-concept request/response and redacted output]`

### Remediation

Use parameterized queries (prepared statements) or safe ORM APIs for all database interactions, and avoid passing user-controlled input to shell commands or OS interpreters altogether (preferring safe native APIs with argument arrays). Apply strict allowlist input validation and enforce the principle of least privilege on database and service accounts.

- **Environment-Specific Notes:** `[TODO: Add specific query/API refactoring details]`
