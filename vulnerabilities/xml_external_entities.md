## XML External Entities (XXE)

### Description

XML External Entities (XXE) vulnerabilities occur when an application parses XML input using a weakly configured parser that permits external entity declarations or DTD processing. Attackers can exploit XXE to read arbitrary local files from the server, perform Server-Side Request Forgery (SSRF) against internal services, scan internal ports, or trigger Denial of Service via entity expansion attacks.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 7.5 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe local file disclosure, SSRF, or service disruption risk]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List endpoints or file upload parsers accepting XML/SVG/DOCX]`
- **Summary of Finding:** `[TODO: Describe how external entities or DTDs are processed by the XML parser]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Submit XML payload containing a DOCTYPE and external ENTITY reference]`
  2. `[TODO: Step 2 — Observe file contents reflected or out-of-band HTTP/DNS callback]`
- **Evidence / Screenshots:** `[TODO: Insert sanitized XML payload and observed parser response/callback]`

### Remediation

Disable DTDs (Document Type Definitions) and external entity resolution entirely in all XML parsers across the codebase. Whenever possible, prefer simpler data formats such as JSON, or use hardened parsing libraries (such as `defusedxml` in Python or explicitly disabling `disallow-doctype-decl` in Java SAX/DOM parsers).

- **Environment-Specific Notes:** `[TODO: Specify XML parser library and configuration flags to harden]`
