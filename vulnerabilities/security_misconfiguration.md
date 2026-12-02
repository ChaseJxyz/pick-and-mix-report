## Security Misconfiguration

### Description

Security Misconfiguration occurs when systems, frameworks, cloud services, or applications are deployed with insecure default settings, unnecessary enabled services or ports, overly permissive CORS or storage policies, unpatched configurations, or verbose stack traces and error messages. Attackers routinely exploit these configuration gaps to gain unauthorized insight or access into the environment.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 6.5 (AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N)]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe exposure of internal architecture, debug interfaces, or misconfigured resources]`

### Affected Assets & Evidence

- **Affected Endpoints / Hosts:** `[TODO: List servers, headers, admin consoles, or cloud buckets]`
- **Summary of Finding:** `[TODO: Describe the specific misconfiguration observed]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Request affected endpoint or inspect HTTP response headers]`
  2. `[TODO: Step 2 — Observe insecure defaults, missing security headers, or exposed debug info]`
- **Evidence / Screenshots:** `[TODO: Insert HTTP headers, configuration output, or error page excerpt]`

### Remediation

Harden all production environments using automated configuration baselines (e.g., CIS Benchmarks), disable debug modes, sample applications, and unused ports/features, and suppress detailed stack traces in favor of generic user error messages. Enforce protective HTTP security headers (`Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options`, `X-Frame-Options`) and strict CORS allowlists.

- **Environment-Specific Notes:** `[TODO: List specific configuration files, headers, or cloud policies to update]`
