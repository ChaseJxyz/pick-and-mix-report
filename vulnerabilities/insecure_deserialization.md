## Insecure Deserialization

### Description

Insecure Deserialization occurs when an application deserializes untrusted or attacker-controlled data without sufficient integrity verification or type restrictions. Depending on the serialization format and available gadget chains in the application's classpath or runtime, attackers can tamper with serialized objects to bypass authentication, manipulate application logic, trigger denial of service, or achieve remote code execution.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.8 (AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe potential RCE, privilege escalation, or data tampering impact]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List endpoints, cookies, headers, or queues accepting serialized objects]`
- **Summary of Finding:** `[TODO: Describe the serialized format (e.g., Java, PHP, Python pickle, .NET) and exposure]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Identify serialized payload in request or storage]`
  2. `[TODO: Step 2 — Supply modified/crafted object and observe server processing]`
- **Evidence / Screenshots:** `[TODO: Insert redacted payload structure and response indicators]`

### Recommendation

#### Remediation

Avoid deserializing untrusted data using native binary or polymorphic object formats; use simple, data-only formats such as JSON with strict schema validation instead. Where serialized objects must cross trust boundaries, sign them with HMAC integrity checks and enforce strict class/type allowlists during deserialization.

- **Environment-Specific Notes:** `[TODO: Add language/framework-specific safe serialization guidance]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Monitor runtime telemetry for unexpected class-loading events, child-process executions from application servers, and deserialization exceptions. Audit codebases via SAST for unsafe deserialization APIs (e.g., `pickle`, Java `ObjectInputStream`, PHP `unserialize`) and alert on tampered token/object signatures.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
