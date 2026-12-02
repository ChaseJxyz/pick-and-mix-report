## Insecure Design

### Description

Insecure Design (aligned with OWASP Top 10: Insecure Design) represents architectural, threat-modeling, and business-logic flaws that cannot be resolved solely through cleaner implementation or patching. It occurs when security requirements, abuse-case analysis, and trust boundaries are omitted during system design—resulting in exploitable workflows such as flawed financial or transactional logic, missing anti-abuse limits, client-side trust assumptions, or inadequate tenant and privilege segregation.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 7.5 (AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe business-logic abuse, financial loss, or architectural exposure]`

### Affected Assets & Evidence

- **Affected Workflows / Components:** `[TODO: List affected features, business workflows, or architectural boundaries]`
- **Summary of Finding:** `[TODO: Describe the design flaw or missing security control in the workflow]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Exercise the workflow using unintended sequence, parameters, or concurrency]`
  2. `[TODO: Step 2 — Observe business-logic bypass or unauthorized state transition]`
- **Evidence / Screenshots:** `[TODO: Insert workflow trace, sequence diagram notes, or request/response proof]`

### Remediation

Establish a secure development lifecycle (SDLC) incorporating OWASP threat modeling during design and architecture reviews to identify trust boundaries and abuse cases before implementation. Adopt vetted secure design patterns and reference architectures, enforce strict server-side business logic and state-machine invariants, limit resource consumption per user/tenant, and write automated unit and integration tests validating both expected use and misuse cases.

- **Environment-Specific Notes:** `[TODO: Add architectural redesign recommendations and compensating controls]`
