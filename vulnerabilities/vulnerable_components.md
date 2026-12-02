## Vulnerable Components

### Description

Vulnerable and Outdated Components occur when an application relies on third-party libraries, frameworks, container images, or OS packages with known security vulnerabilities (CVEs), or runs unsupported software versions that no longer receive security patches. Attackers frequently scan for and exploit publicly disclosed vulnerabilities in common dependencies to compromise applications or underlying servers.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: Reference highest applicable CVE score]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe exploitability and impact of the affected component(s)]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Components & Versions:** `[TODO: List package/software name, detected version, and known CVEs]`
- **Affected Hosts / Repositories:** `[TODO: List target servers or manifest files]`
- **Summary of Finding:** `[TODO: Describe how the outdated component was identified and whether vulnerable functionality is reachable]`
- **Evidence / Screenshots:** `[TODO: Insert version banners, SCA scan output, or CVE references]`

### Recommendation

#### Remediation

Maintain an accurate Software Bill of Materials (SBOM), remove unused dependencies, and upgrade all vulnerable components to supported, patched versions. Integrate automated dependency and container vulnerability scanning (SCA) into CI/CD pipelines and subscribe to vendor security advisories for timely patching.

- **Environment-Specific Notes:** `[TODO: List target upgrade versions and compatibility testing notes]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Run automated dependency and container vulnerability scanners (SCA) on every build and on a daily schedule against updated CVE feeds. Alert on unsupported end-of-life software banners or newly disclosed critical CVEs affecting deployed artifacts.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
