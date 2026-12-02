## Sensitive Data Exposure

### Description

Sensitive Data Exposure occurs when confidential information—such as personally identifiable information (PII), credentials, API tokens, payment data, or internal secrets—is inadvertently exposed through unencrypted channels, API responses, backups, source code repositories, browser caching, or overly verbose logs. Unauthorized disclosure can result in regulatory penalties, identity theft, and follow-on compromise.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 7.5 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe data classification exposed and compliance/reputational impact]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List endpoints, files, or responses exposing sensitive data]`
- **Data Types Exposed:** `[TODO: e.g., PII, API keys, password hashes, internal tokens]`
- **Summary of Finding:** `[TODO: Describe how and where the sensitive data is exposed]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1]`
  2. `[TODO: Step 2]`
- **Evidence / Screenshots:** `[TODO: Insert heavily redacted proof of exposed fields]`

### Remediation

Classify all sensitive data and minimize its collection, retention, and transmission. Filter API responses using explicit DTOs/allowlists so internal fields are never returned to clients, disable caching (`Cache-Control: no-store`) on sensitive responses, rotate any exposed credentials immediately, and enforce encryption in transit and at rest.

- **Environment-Specific Notes:** `[TODO: Specify secrets to rotate and fields to strip from responses]`
