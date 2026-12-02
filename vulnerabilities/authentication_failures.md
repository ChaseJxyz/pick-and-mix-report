## Authentication Failures

### Description

Authentication Failures (aligned with OWASP Top 10: Identification and Authentication Failures) occur when an application fails to properly confirm a user's identity, manage authentication credentials, or protect active session state. Common weaknesses include permitting automated credential stuffing or brute-force attacks, allowing weak or default passwords, insecure credential recovery flows, missing or ineffective multi-factor authentication (MFA), exposing session identifiers in URLs, and failing to rotate or invalidate session tokens upon login, privilege change, logout, or timeout.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.1 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe account takeover risk, unauthorized impersonation, and privileged access exposure]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List login, password reset, MFA, SSO, or session management endpoints]`
- **Summary of Finding:** `[TODO: Describe the specific identification, credential, or session management weakness]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1]`
  2. `[TODO: Step 2]`
  3. `[TODO: Step 3]`
- **Evidence / Screenshots:** `[TODO: Insert token analysis, cookie attributes, or authentication flow evidence]`

### Recommendation

#### Remediation

Follow OWASP authentication best practices: implement phishing-resistant or standard Multi-Factor Authentication (MFA), eliminate default credentials, and enforce password length and complexity aligned with NIST 800-63B while checking against known breached password lists. Apply rate limiting, progressive delays, and anomaly detection to defend against credential stuffing and brute-force attacks, return uniform non-enumerating error messages, and use a hardened server-side session manager that generates high-entropy session IDs with `HttpOnly`, `Secure`, and `SameSite` flags and invalidates tokens on logout and idle/absolute timeouts.

- **Environment-Specific Notes:** `[TODO: Add identity provider, MFA, or session-timeout remediation steps]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Monitor authentication logs for spikes in failed login attempts, password spraying across accounts, impossible-travel logins, concurrent sessions from anomalous IP ranges, and unexpected MFA resets or token revocations. Integrate automated SIEM alerts and periodic credential-exposure checks to detect compromised accounts early.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
