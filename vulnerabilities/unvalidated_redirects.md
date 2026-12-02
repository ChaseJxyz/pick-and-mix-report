## Unvalidated Redirects

### Description

Unvalidated Redirects and Forwards occur when an application accepts an untrusted URL or destination parameter and redirects the user's browser (or forwards the request) to that target without validation. Attackers abuse open redirects hosted on trusted domains to craft convincing phishing links or bypass URL allowlists in OAuth and SSO flows.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 4.7 (AV:N/AC:L/PR:N/UI:R/S:C/C:N/I:L/A:N)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe phishing risk and potential OAuth token leakage]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List endpoints and redirect parameters (e.g., ?next=, ?redirect_uri=)]`
- **Summary of Finding:** `[TODO: Describe how external destinations are accepted without validation]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Supply an external domain in the redirect parameter]`
  2. `[TODO: Step 2 — Observe HTTP 301/302 Location header or client-side redirect to external site]`
- **Evidence / Screenshots:** `[TODO: Insert HTTP request/response showing arbitrary Location header]`

### Recommendation

#### Remediation

Avoid accepting full destination URLs from user input; instead, map fixed internal destination identifiers (e.g., numeric IDs or keys) to known safe paths server-side. If arbitrary URLs must be supported, strictly validate the parsed scheme (`https` only) and exact hostname against an explicit allowlist, rejecting protocol-relative URLs (`//example.com`) and userinfo tricks.

- **Environment-Specific Notes:** `[TODO: Add allowlisted redirect domains or parameter changes]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Monitor application and proxy logs for redirect parameters (`next`, `url`, `redirect_uri`) containing external domains, protocol-relative URLs (`//`), or suspicious encodings, and alert on anomalous outbound 3xx redirect patterns.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
