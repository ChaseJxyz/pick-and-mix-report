## Broken Authentication

### Description

Broken Authentication encompasses weaknesses in how an application verifies user identities and manages authenticated sessions. Flaws such as weak password policies, predictable session tokens, missing multi-factor authentication (MFA), improper session invalidation upon logout, or exposed session identifiers in URLs can allow attackers to hijack accounts or impersonate legitimate users.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.1 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe account takeover risk and privileged access exposure]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List authentication, SSO, or session management endpoints]`
- **Summary of Finding:** `[TODO: Describe the specific authentication or session management weakness]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1]`
  2. `[TODO: Step 2]`
  3. `[TODO: Step 3]`
- **Evidence / Screenshots:** `[TODO: Insert token analysis, cookie flags, or authentication flow evidence]`

### Remediation

Enforce strong password requirements, require MFA for privileged and external-facing accounts, and use cryptographically random, server-generated session identifiers with `HttpOnly`, `Secure`, and `SameSite` cookie attributes. Rotate session tokens after login or privilege changes, and invalidate sessions server-side upon logout or expiration.

- **Environment-Specific Notes:** `[TODO: Add identity provider or framework-specific remediation steps]`
