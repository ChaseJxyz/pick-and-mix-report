## Cryptographic Issues

### Description

Cryptographic Issues arise when sensitive data is transmitted or stored using weak, deprecated, or improperly implemented cryptographic algorithms, protocols, or key management practices. Examples include outdated TLS versions, weak cipher suites, hardcoded encryption keys, insecure hashing algorithms (such as MD5 or SHA-1 for passwords), or predictable random number generation.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 7.4 (AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe exposure of credentials, PII, or traffic interception risks]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List hosts, ports, services, or storage components]`
- **Summary of Finding:** `[TODO: Specify weak protocols, ciphers, certificate issues, or key handling flaws]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Inspect TLS configuration or stored cryptographic artifacts]`
  2. `[TODO: Step 2 — Verify acceptance of weak ciphers or predictable outputs]`
- **Evidence / Screenshots:** `[TODO: Insert TLS scan output or configuration snippets]`

### Remediation

Enforce TLS 1.2 or TLS 1.3 with strong AEAD cipher suites (such as AES-GCM or ChaCha20-Poly1305) and disable legacy protocols (SSLv3, TLS 1.0, TLS 1.1) and weak ciphers. Use modern, salted adaptive password hashing (Argon2id or bcrypt), authenticated encryption (AES-GCM) for sensitive data at rest, and centralized key management with regular key rotation.

- **Environment-Specific Notes:** `[TODO: Add specific cipher/certificate/key-vault remediation steps]`
