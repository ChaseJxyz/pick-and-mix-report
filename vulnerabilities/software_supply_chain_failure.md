## Software Supply Chain Failure

### Description

Software Supply Chain Failures (aligned with OWASP Top 10: Software Supply Chain Failures) encompass vulnerabilities, compromises, and breakdowns across the software build, packaging, distribution, and dependency ecosystem. Risks include relying on outdated, unmaintained, or malicious direct and transitive third-party libraries, consuming artifacts from compromised package registries or container repositories, insufficient hardening of CI/CD pipelines and build runners, and lacking visibility into component provenance.

### Risk Evaluation

- **Threat Level:** `[TODO: Critical / High / Medium / Low]`
- **Risk Rating:** `[TODO: Evaluate overall risk (Risk = Threat * Vulnerability * Impact per NIST SP 800-30).]`

#### Risk Level

- **Severity:** `[TODO: Critical / High / Medium / Low]`
- **CVSS v3.1 Score:** `[TODO: e.g., 8.1 (AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H)]`

#### Impact

- **Business & Technical Impact:** `[TODO: Describe potential compromise of build pipelines, production hosts, or downstream users]`

#### Likelihood

- **Likelihood Rating:** `[TODO: High / Medium / Low]`
- **Factors:** `[TODO: Evaluate ease of access, level of access gained, difficulty of discovery/exploitation, and asset value.]`

### Affected Assets & Evidence

- **Affected Components / Pipelines:** `[TODO: List vulnerable dependencies, package manifests, registries, or CI/CD workflows]`
- **Summary of Finding:** `[TODO: Describe the exposed dependency, unverified artifact source, or build-pipeline weakness]`
- **Steps to Reproduce:**
  1. `[TODO: Step 1 — Inspect dependency tree, lockfiles, container base images, or CI/CD configuration]`
  2. `[TODO: Step 2 — Verify presence of compromised/vulnerable component or unverified build step]`
- **Evidence / Screenshots:** `[TODO: Insert SBOM/SCA output, CVE details, or pipeline configuration excerpts]`

### Recommendation

#### Remediation

Follow OWASP supply-chain security guidance: maintain an up-to-date Software Bill of Materials (SBOM), remove unused dependencies, and continuously monitor and patch direct and transitive components. Pin dependency versions using lockfiles and cryptographic hashes, pull packages and base images only from vetted or mirrored internal registries, require signed commits and artifact provenance attestations, and harden CI/CD pipelines with least-privilege credentials and isolated build environments.

- **Environment-Specific Notes:** `[TODO: List specific packages, base images, or CI/CD controls to remediate]`
- **Alternative Mitigations:** `[TODO: Document compensating controls or alternative remediation options if primary fix is delayed]`

#### Detection

Integrate continuous Software Composition Analysis (SCA), container image scanning, and SBOM drift monitoring into CI/CD and runtime environments. Alert immediately on newly published CVEs, typosquatted packages, or anomalous outbound network calls from build runners.

- **Detection & Monitoring Notes:** `[TODO: Add SIEM queries, WAF/IDS rules, or log alerting thresholds]`
