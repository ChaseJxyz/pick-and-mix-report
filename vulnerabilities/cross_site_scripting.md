## Cross Site Scripting (XSS)

### Description

Cross-Site Scripting (XSS) occurs when an application includes untrusted user-supplied data in a web page without proper validation or context-aware output encoding. This enables an attacker to execute arbitrary JavaScript in a victim's browser, potentially leading to session hijacking, credential theft, unauthorized actions on behalf of the user, or malicious redirections.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 6.1 (AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe stored/reflected/DOM XSS impact on end users or administrators]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List vulnerable URLs, parameters, and input fields]`
- **XSS Type:** `[TODO: Stored / Reflected / DOM-based]`
- **Summary of Finding:** `[TODO: Describe where input is reflected or stored without sanitization/encoding]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Submit payload to vulnerable parameter or form]`
  2. `[TODO: Step 2 — Render the affected page and observe script execution]`
- **Evidence / Screenshots:** `[TODO: Insert sanitized PoC payload and browser/DOM evidence]`

### Recommendation

#### Remediation

Apply context-aware output encoding (HTML body, attribute, JavaScript, and URL contexts) whenever rendering untrusted data, and use modern templating engines or frameworks that auto-escape by default. Sanitize rich HTML inputs using a well-maintained allowlist library, enforce a strict Content Security Policy (CSP), and mark sensitive cookies `HttpOnly`.

- **Environment-Specific Notes:** `[TODO: Add framework-specific encoding and CSP header guidance]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Enable Content Security Policy (CSP) violation reporting (`report-to` / `report-uri`) to detect unauthorized inline script execution, monitor WAF logs for XSS payload patterns, and run automated DAST and SAST scans in CI/CD to catch unencoded output sinks.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
