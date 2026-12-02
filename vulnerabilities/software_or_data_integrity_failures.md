## Software or Data Integrity Failures

### Description

Software or Data Integrity Failures (aligned with OWASP Top 10: Software and Data Integrity Failures) occur when code, updates, plugins, or critical data are trusted and executed without verifying their origin or integrity. Common examples include loading third-party scripts or libraries from public CDNs without Subresource Integrity (SRI), applying unsigned software or firmware updates, allowing unauthorized modifications in CI/CD deployment pipelines, or deserializing untrusted objects without cryptographic integrity checks or type restrictions.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.1 (AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe risk of remote code execution, tampered updates, or client-side script injection]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Artifacts:** `[TODO: List update mechanisms, external script tags, CI/CD jobs, or serialized data sinks]`
- **Summary of Finding:** `[TODO: Describe the missing integrity verification, signature check, or SRI attribute]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Inspect update flow, HTML external script/style includes, or serialized payloads]`
  2. `[TODO: Step 2 — Verify absence of cryptographic signature, checksum, or SRI enforcement]`
- **Evidence / Screenshots:** `[TODO: Insert HTML snippet, update manifest, or payload analysis]`

### Recommendation

#### Remediation

Follow OWASP integrity controls: verify digital signatures or cryptographic checksums on all software updates, plugins, and external artifacts before installation or execution, and apply Subresource Integrity (`integrity` hashes) to third-party scripts and stylesheets. Ensure dependencies are retrieved from trusted repositories, enforce peer review and signed builds in CI/CD pipelines, and avoid passing unsigned or unvalidated serialized objects across trust boundaries.

- **Environment-Specific Notes:** `[TODO: Add specific SRI hashes, signing verification, or pipeline hardening steps]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Monitor CI/CD pipelines for unsigned artifacts, unauthorized workflow modifications, or unverified dependency sources, and enable CSP/SRI violation reporting to detect tampered third-party scripts in client browsers.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
