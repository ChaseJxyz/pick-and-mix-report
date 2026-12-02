## Insecure Deserialization

### Description

Insecure Deserialization occurs when an application deserializes untrusted or attacker-controlled data without sufficient integrity verification or type restrictions. Depending on the serialization format and available gadget chains in the application's classpath or runtime, attackers can tamper with serialized objects to bypass authentication, manipulate application logic, trigger denial of service, or achieve remote code execution.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.8 (AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe potential RCE, privilege escalation, or data tampering impact]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List endpoints, cookies, headers, or queues accepting serialized objects]`
- **Summary of Finding:** `[TODO: Describe the serialized format (e.g., Java, PHP, Python pickle, .NET) and exposure]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Identify serialized payload in request or storage]`
  2. `[TODO: Step 2 — Supply modified/crafted object and observe server processing]`
- **Evidence / Screenshots:** `[TODO: Insert redacted payload structure and response indicators]`

### Remediation

Avoid deserializing untrusted data using native binary or polymorphic object formats; use simple, data-only formats such as JSON with strict schema validation instead. Where serialized objects must cross trust boundaries, sign them with HMAC integrity checks and enforce strict class/type allowlists during deserialization.

- **Environment-Specific Notes:** `[TODO: Add language/framework-specific safe serialization guidance]`
