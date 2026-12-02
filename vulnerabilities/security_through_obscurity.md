## Security through Obscurity

### Description

Security through Obscurity occurs when a system relies on secrecy of its implementation, hidden URLs, undisclosed endpoints, client-side obfuscation, or non-standard protocols as a primary security control rather than enforcing real authentication, authorization, and cryptography. Once an attacker discovers the hidden mechanism via reconnaissance, source inspection, or traffic analysis, the control fails completely.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 5.3 (AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe impact once hidden endpoints or mechanisms are discovered]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List hidden endpoints, encoded parameters, or client-side checks]`
- **Summary of Finding:** `[TODO: Describe the obscured mechanism used in place of proper security controls]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Discover hidden path, parameter, or reversible encoding]`
  2. `[TODO: Step 2 — Access resource or bypass control directly]`
- **Evidence / Screenshots:** `[TODO: Insert discovered path, decoded artifact, or client-side source snippet]`

### Remediation

Never rely on hidden endpoints, obfuscated code, or client-side validation to protect sensitive functionality or data. Implement robust, server-side authentication, authorization, and standard cryptographic protections assuming attackers have full knowledge of the system's architecture and endpoints.

- **Environment-Specific Notes:** `[TODO: Specify which obscured components require formal access controls]`
