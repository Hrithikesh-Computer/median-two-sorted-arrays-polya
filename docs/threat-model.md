# Threat Model

**Scope:** the median-variant Python package, its tests and documentation, dependency installation, and CI. This is a lightweight STRIDE review, not a security certification.

## Assets and boundaries

- Correctness of algorithm results and the caller's input data.
- Package source, test suite, build artifacts, and dependency environment.
- Trust boundaries: caller-provided values to library functions; contributor changes to CI; dependencies to the build and test environment.

## STRIDE review

| Threat | Scenario | Existing controls and evidence | Remaining gap |
|---|---|---|---|
| Spoofing | A compromised contributor account submits malicious code or workflow changes. | GitHub authenticates contributors; CI runs tests and lint. | Repository-side identity assurance and branch-protection settings are not established here. |
| Tampering | Input violates sortedness assumptions or a code change alters rank selection. | The base partition method offers opt-in sortedness validation; tests exercise variants and compare with reference methods. | Validation is opt-in for the fast path, and test coverage cannot prove every input contract. |
| Repudiation | A result or performance claim cannot be traced to its algorithm and test evidence. | Articles document assumptions; tests and Git history provide a review trail. | There is no external acceptance or reproducibility attestation for every variant. |
| Information disclosure | Private values are copied into public examples, tests, or issue reports. | The package has no network client or persistence layer. | Contributors must still avoid adding real personal or confidential data. |
| Denial of service | Very large inputs make linear reference methods or validation expensive. | The fast base method has a documented logarithmic search; validation and reference methods document higher costs. | There is no global input-size limit or resource budget for library callers. |
| Elevation of privilege | A malicious dependency or CI workflow gains execution in the build environment. | CI builds and tests the package; workflow and dependency changes are reviewable. | Test dependencies use version ranges and no repository-side branch-protection guarantee is asserted. |

## Operating guidance

- Select a variant only after checking its documented input and complexity contract.
- Treat caller data and dependency updates as untrusted; do not place secrets in fixtures or public issue reports.
- Do not interpret sortedness validation or a passing test suite as a general security boundary.
