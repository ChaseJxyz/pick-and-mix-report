## Vulnerable Components

### Description

Vulnerable and Outdated Components occur when an application relies on third-party libraries, frameworks, container images, or OS packages with known security vulnerabilities (CVEs), or runs unsupported software versions that no longer receive security patches. Attackers frequently scan for and exploit publicly disclosed vulnerabilities in common dependencies to compromise applications or underlying servers.

### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: Reference highest applicable CVE score]`
- **Likelihood:** `[TODO: High / Medium / Low]`
- **Business Impact:** `[TODO: Describe exploitability and impact of the affected component(s)]`

### Affected Assets & Evidence

- **Affected Components & Versions:** `[TODO: List package/software name, detected version, and known CVEs]`
- **Affected Hosts / Repositories:** `[TODO: List target servers or manifest files]`
- **Summary of Finding:** `[TODO: Describe how the outdated component was identified and whether vulnerable functionality is reachable]`
- **Evidence / Screenshots:** `[TODO: Insert version banners, SCA scan output, or CVE references]`

### Remediation

Maintain an accurate Software Bill of Materials (SBOM), remove unused dependencies, and upgrade all vulnerable components to supported, patched versions. Integrate automated dependency and container vulnerability scanning (SCA) into CI/CD pipelines and subscribe to vendor security advisories for timely patching.

- **Environment-Specific Notes:** `[TODO: List target upgrade versions and compatibility testing notes]`
