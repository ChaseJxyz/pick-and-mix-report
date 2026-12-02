## Cryptographic Failures

### Description

Cryptographic Failures (aligned with OWASP Top 10: Cryptographic Failures) occur when sensitive data—such as credentials, personally identifiable information (PII), health or payment records, or session tokens—is exposed or compromised due to missing, weak, deprecated, or improperly implemented cryptography. Common causes include transmitting data in cleartext (HTTP, unencrypted internal links), using weak or broken algorithms (such as MD5, SHA-1, RC4, or ECB mode), poor key management or hardcoded secrets, insufficient entropy in random number generation, and missing certificate validation.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 7.4 (AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe exposure of credentials, PII, financial data, or traffic interception risks]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List hosts, ports, services, APIs, or storage components]`
- **Summary of Finding:** `[TODO: Specify cleartext transmission, weak TLS/ciphers, weak hashing, or key management flaws]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Inspect transport encryption, certificate chain, or stored cryptographic artifacts]`
  2. `[TODO: Step 2 — Verify acceptance of weak protocols/ciphers or unencrypted/weakly hashed data]`
- **Evidence / Screenshots:** `[TODO: Insert TLS scan results, response headers, or redacted configuration snippets]`

### Recommendation

#### Remediation

Follow OWASP cryptographic guidance by classifying all processed and stored data, minimizing retention of sensitive data, and encrypting all sensitive data both in transit and at rest. Enforce TLS 1.2 or TLS 1.3 with strong authenticated encryption (AEAD) cipher suites, enable HSTS, and disable legacy protocols and weak ciphers. Store passwords using modern, salted adaptive hashing functions (such as Argon2id, scrypt, bcrypt, or PBKDF2), use cryptographically secure random number generators, disable caching on responses containing sensitive data, and manage keys centrally with regular rotation.

- **Environment-Specific Notes:** `[TODO: Add specific protocol, cipher suite, hashing, or key-vault remediation steps]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Continuously scan external and internal endpoints for deprecated TLS versions, weak cipher suites, and expiring or self-signed certificates. Use secret-scanning tools in repositories and CI/CD pipelines to detect hardcoded keys, and audit storage buckets/databases for unencrypted sensitive fields.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
