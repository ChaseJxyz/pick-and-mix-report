## Broken Access Control

### Description

Broken Access Control occurs when an application fails to properly enforce restrictions on what authenticated or unauthenticated users are allowed to do. Attackers can exploit these flaws to bypass authorization checks, access unauthorized functionality or sensitive data, modify records belonging to other users (e.g., via Insecure Direct Object References), or escalate privileges to administrative levels.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.6 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:L)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe potential impact on confidentiality, integrity, and availability]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List affected URLs, API endpoints, or system paths]`
- **Summary of Finding:** `[TODO: Describe the specific access control bypass observed during testing]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — e.g., Authenticate as a low-privilege user]`
  2. `[TODO: Step 2 — e.g., Replay request with modified object ID or privileged endpoint]`
  3. `[TODO: Step 3 — Observe unauthorized response or state change]`
- **Evidence / Screenshots:** `[TODO: Insert HTTP request/response snippets or reference appendix figures]`

### Remediation

Enforce deny-by-default authorization checks server-side for every request and resource access, rather than relying on client-side controls or hidden UI elements. Validate object ownership and role permissions using centralized, well-tested access control middleware, and disable directory listing or unnecessary administrative endpoints.

- **Environment-Specific Notes:** `[TODO: Add application-specific remediation recommendations and target owners]`
