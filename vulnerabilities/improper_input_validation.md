## Improper Input Validation

### Description

Improper Input Validation occurs when an application processes untrusted input without verifying its type, length, format, range, or business logic constraints. Missing or weak server-side validation can lead to application crashes, business logic bypasses (such as negative quantities or price tampering), path traversal, or downstream injection vulnerabilities.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 6.5 (AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe data integrity, logic abuse, or availability consequences]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List affected forms, API parameters, or file upload handlers]`
- **Summary of Finding:** `[TODO: Describe the malformed or out-of-bounds input accepted by the server]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Intercept request and supply unexpected type, range, or characters]`
  2. `[TODO: Step 2 — Observe unexpected server behavior or accepted state change]`
- **Evidence / Screenshots:** `[TODO: Insert request/response payloads demonstrating missing validation]`

### Recommendation

#### Remediation

Implement strict server-side allowlist validation for all user-controlled input, checking data types, character sets, lengths, and numeric bounds before processing. Treat client-side validation solely as a usability aid, and reject malformed requests with consistent, non-verbose error responses.

- **Environment-Specific Notes:** `[TODO: Add schema validation or endpoint-specific rules]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Log server-side schema and validation rejections (HTTP 400/422) with correlation IDs, alert on repeated malformed payloads or boundary-tampering attempts (such as negative quantities or path-traversal sequences), and enforce automated SAST/DAST input fuzzing in CI/CD.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
