# dynamic-report-engine — Implementation Roadmap

**Canonical roadmap** · 2026-12-14 · **IN PROGRESS — P0 security blocker identified**

Repository: `binesheb/dynamic-report-engine`. Establish scope, users, platforms, data classification, interfaces, integrations and lifecycle from committed evidence. Do not infer missing requirements or claim untested controls.

## Standards

Apply proportionately: [NIST SSDF SP 800-218 v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) for secure SDLC; [OWASP ASVS 5.0.0](https://asvs.owasp.org/), [OWASP Top 10](https://owasp.org/www-project-top-ten/) and [Cheat Sheets](https://cheatsheetseries.owasp.org/) for web/API; [CWE](https://cwe.mitre.org/) for weakness classification; [SLSA v1.2](https://slsa.dev/spec/v1.2/) and [OpenSSF Scorecard](https://scorecard.dev/) for supply chain; applicable [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) and vendor hardening. Select risk-appropriate controls and adapt for data, mobile, desktop, embedded, device or infra systems. This is not a certification claim.

## Requirements and architecture

- [ ] Identify PRD/product brief or record its absence and decision whether needed.
- [ ] Trace requirements to source/config, tests and acceptance evidence.
- [ ] Reconcile stale/conflicting docs; define authoritative source per topic.
- [ ] Document architecture, interfaces, data flows, trust boundaries, threat model and ADRs.
- [ ] Link related security, deployment, release and operations documents.

## Phases

| Phase | Deliverable / exit gate | Status |
|---|---|---|
| P0 Discovery | Inventory PRD, code, tests, dependencies, CI, deployment and docs | NOT ASSESSED |
| P1 Design | Architecture, threat model, data flows, ADRs and acceptance criteria | NOT ASSESSED |
| P2 Foundation | Reproducible build, config/secrets, CI and test harness | NOT ASSESSED |
| P3 Delivery | Traceable features and acceptance tests | NOT ASSESSED |
| P4 Assurance | Security, SCA, static, integration, resilience and recovery tests | NOT ASSESSED |
| P5 Release | Versioning, notes, SBOM, provenance/signing where feasible, deploy/rollback | NOT ASSESSED |
| P6 Operations | Monitoring, alerting, backups/restore, support and vulnerability response | NOT ASSESSED |

## Security and privacy workstream

- [ ] Threat model assets, entry points, trust boundaries and abuse cases.
- [ ] Verify authentication, authorization, least privilege and device/site isolation as relevant.
- [ ] Validate inputs/outputs, injection, file handling, rate limits and abuse controls.
- [ ] Scan secrets; protect credentials in source, logs, CI, images and release artifacts.
- [ ] Review encryption, key/certificate lifecycle, data minimization, retention, deletion and audit.
- [ ] Review dependencies, provenance, licenses, patching, CI permissions, branch protection and workflow pinning.
- [ ] Review network/host/container exposure, service accounts, filesystem permissions and backup/restore.
- [ ] For firmware/devices: device enrollment, debug interfaces, secure boot, signed OTA, anti-rollback and recovery.
- [ ] Track findings with stable ID, severity, confidence, path/line evidence, impact, control mapping, remediation, verification and residual risk.

## Quality and release gates

- [ ] Unit, integration, end-to-end and negative/authorization tests.
- [ ] Static analysis, lint/type checks, dependency/SCA, license and secret scans.
- [ ] IaC/container/device/configuration checks where applicable.
- [ ] SBOM and artifact integrity/provenance; signing where supported.
- [ ] Compatibility, performance and resilience tests as appropriate.
- [ ] Backup restore, migration, rollback and disaster recovery rehearsal for stateful systems.
- [ ] Release requires CI evidence and no unresolved release-blocking findings.

## Deployment and documentation

Document prerequisites, environments, configuration, ports/network flows, secret provisioning, data persistence, migrations, health checks, monitoring, backups/restore, update, rollback, support and EOL. Maintain authoritative PRD, architecture/ADR, SECURITY, testing, installation, operations/recovery and troubleshooting documents where needed; cross-link and avoid duplicate conflicting instructions.

## Work register

Statuses: **NOT ASSESSED, OPEN, PLANNED, IN PROGRESS, BLOCKED, FIXED—UNVERIFIED, VERIFIED, ACCEPTED RISK**. VERIFIED requires implemented fix, test/evidence, reviewer and date. Accepted risk requires rationale, approver and review date.

| ID | Task | Priority | Status | Acceptance evidence |
|---|---|---|---|---|
| ENG-001 | Repository and requirements baseline | High | NOT ASSESSED | Inventory and traceability |
| SEC-001 | Threat model and applicable security review | High | NOT ASSESSED | Threat model and mapped tests |
| QA-001 | Automated quality/security gates | High | NOT ASSESSED | CI reports |
| OPS-001 | Deployment, rollback and recovery validation | High | NOT ASSESSED | Rehearsal or justified N/A |

Each finding must include severity, confidence, path/line, evidence, impact, standard mapping, remediation, verification criteria, dependencies, known owner and residual risk.

## Change control

Documentation-only changes may proceed. Production, credentials, personal data, network exposure, firmware, destructive migrations and persistent storage require explicit approval, backup, change plan and rollback. Never claim a fix without implementation and verification. Reassess every audit cycle; preserve history.

## Review log

| Date | Result |
|---|---|
| 2026-12-14 | Baseline created; project-specific state NOT ASSESSED pending evidence-based audit |


## Evidence-based security findings — 2026-12-14

| ID | Severity | Finding | Evidence | Status | Tracking |
|---|---|---|---|---|---|
| REPORTFORGE-SEC-001 | P0 | Unauthenticated report/query management and predictable encryption key | backend/main.py exposes connection/report/query CRUD and execution without auth; deterministic Fernet fallback key; regex-only read-only SQL filter; docker-compose publishes 8000 on host interfaces. | OPEN — no fix claimed | https://github.com/binesheb/dynamic-report-engine/issues/12 |

### Required release gate
Do not use real employee/customer data, production credentials, or public network exposure until this finding is remediated and verified with negative tests, network checks, and CI evidence. See the linked issue for required remediation and acceptance criteria.


## Evidence refresh — 2026-12-15 07:24 IST

### Reviewed artifacts and boundaries

Reviewed: `README.md`, `backend/main.py`, `backend/requirements.txt`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`, `UPDATE.md`, and the open production-blocker issue #12. Directory listings confirmed `backend/main.py` and `backend/requirements.txt`; a root `tests/` directory was not found. The checked root paths `SECURITY.md`, `ROADMAP.md`, `package.json`, `pyproject.toml`, and `requirements.txt` returned 404; the backend requirements file is authoritative among the inspected dependency manifests. This is not a full repository tree or history audit.

### Confirmed source/configuration evidence

| Evidence | Observation | Risk / mapping |
|---|---|---|
| `backend/main.py` — module initialization | If `REPORTFORGE_SECRET_KEY` is absent, a deterministic hard-coded Fernet key is generated from a constant byte string. | Predictable encryption key for stored external DB passwords; CWE-321 / CWE-798, OWASP Cryptographic Failures. |
| `backend/main.py` — route declarations | Navigation, connections, reports, query-test and report-run routes have no visible authentication or authorization dependencies. | Unauthenticated management/query surface; CWE-306 / CWE-862, OWASP Broken Access Control. |
| `backend/main.py` — `safe()` and `execute()` | Read-only classification is regex/keyword based; external query execution uses the configured connection identity without visible read-only transaction enforcement. | SQL validation bypass and possible write execution with overprivileged DB credentials; CWE-89. Database-side least privilege is mandatory regardless of parser. |
| `backend/main.py` — exception handlers | Database connection/query exceptions are included in HTTP 400 response text. | Potential disclosure of host, database, driver and query details; CWE-209. |
| `docker-compose.yml` | `8000:8000` publishes the service on host interfaces; persistent data is mounted from `./data`. | Network exposure depends on host firewall/proxy; default deployment is not loopback-only. Stateful data requires tested backup/restore. |
| `Dockerfile` | Uses `python:3.12-slim`, installs unpinned-at-image-digest base image, and does not declare a non-root user or health check. | Container hardening and reproducibility gaps; assess CIS Docker Benchmark and image pinning. |
| `.github/workflows/ci.yml` | Checkout/setup-python actions are pinned to commit SHAs; workflow grants `contents: read`; it only installs dependencies, runs `pip check`, and compiles Python. | Positive least-privilege/pinning practice. No tests, SAST, SCA, secret scan, license review or SBOM evidenced by this workflow. |
| `UPDATE.md` | Manual update and commit-based rollback instructions exist. | Rollback procedure does not itself prove persistent-data backup or migration rollback. |

### Finding status and required gates

`REPORTFORGE-SEC-001` remains **OPEN — Critical / P0**. Confidence: **High** for the source/configuration observations above. Affected assets: report/navigation configuration, stored external database credentials, query execution, external database contents, and host-published API. Impact: unauthorized users able to reach the service may manipulate configuration or execute queries; predictable fallback key may expose stored credentials where the fallback is used. Residual risk remains critical until all acceptance criteria in issue #12 are met.

Required verification before any production use:
1. Anonymous requests to every non-public API route return 401; role and object-level authorization tests cover cross-user/tenant access.
2. Startup fails closed in non-development mode when the encryption key is missing or weak; key generation, storage and rotation/re-encryption are documented and tested.
3. Dedicated external DB identities are read-only at the database privilege and transaction/session layers; tests prove writes fail even when application query filtering is bypassed.
4. SQL parser enforces a single statement and dialect-aware policy; statement timeout, result row/byte limits and authorization are tested.
5. Database exceptions are logged safely server-side and redacted in API responses.
6. Compose binds to loopback or a documented private interface by default; external exposure requires an explicit reviewed reverse-proxy/firewall configuration.
7. Container runs non-root with appropriate filesystem restrictions; base image and Python dependencies are scanned and updated through controlled review.
8. CI runs automated unit/integration/negative security tests, static analysis, SCA, secret and license scans; generate an SBOM and provenance/signing evidence where feasible.
9. Backup restore and deployment rollback are rehearsed against persistent `./data`; record reviewer, date, commands and outcome before marking VERIFIED.

### Review limitations

No tests, builds, SCA, secret scanning, container scanning, runtime requests, database connections, penetration tests, backup restores or production host checks were performed in this cycle. No fix is claimed. ASVS 5.0.0 Level 2 is the provisional verification target for this web/API service, subject to threat-model confirmation. Relevant mappings include NIST SSDF PO.3/PW.5/RV.1, OWASP ASVS 5.0 access control, authentication, cryptography, validation and error handling requirements, CWE-306/321/798/862/89/209, and applicable SLSA/OpenSSF/CIS controls. Mapping is a work plan, not a compliance assertion.


## Evidence refresh — 2026-12-16 02:24 IST

### Inventory and review scope

The connected-account inventory returned 55 repositories in one page: 43 public and 12 private; none of the returned repositories reported archived status. Code-search indexing was unavailable for all 55. The complete recursive tree for this repository was retrieved with `truncated=false`; it contains the application backend/frontend, Docker files, CI, dependency manifest, update instructions and this canonical roadmap. The only dependency manifest identified in the tree is `backend/requirements.txt`; no test directory or test files were present in the retrieved tree. No separate PRD, architecture/ADR, SECURITY policy, migration suite, lockfile, SBOM or operations/backup runbook was identified in the retrieved tree.

Reviewed this cycle: `README.md`, `backend/main.py`, `backend/requirements.txt`, `frontend/app.js`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`, `UPDATE.md`, this roadmap, and existing GitHub issue #12. The open issue #12 and `REPORTFORGE-SEC-001` remain OPEN; no remediation was observed in the current source.

### New finding

| ID | Severity / confidence | Evidence | Impact / affected assets | Status |
|---|---|---|---|---|
| REPORTFORGE-SEC-002 | Medium / High | `backend/main.py:50` sets the SQL Server ODBC connection option `TrustServerCertificate=yes`. | The SQL Server client does not validate the server certificate chain/identity for this connection. A network attacker able to intercept the database connection could impersonate the server and potentially observe or alter traffic, including queries and returned business data. Affected assets: SQL Server connection credentials, query confidentiality/integrity, and report data. | OPEN |

**Remediation:** Remove the certificate-validation bypass. Configure SQL Server with a trusted certificate whose subject/SAN matches the configured server name; install the issuing CA in the runtime trust store; keep encryption enabled and validate the certificate. Do not replace validation with an unverified self-signed certificate or a global trust-all setting. Document a controlled certificate renewal process.

**Verification criteria:** (1) A connection to a SQL Server endpoint with a valid trusted certificate and matching hostname succeeds. (2) An untrusted, expired, revoked where revocation checking is configured, or hostname-mismatched certificate fails closed. (3) A TLS inspection/connection test confirms certificate validation is enabled. (4) CI or an integration test covers the connection configuration without requiring production credentials. Record test output, reviewer and date before changing status to VERIFIED.

**Residual risk:** Until fixed and tested, confidentiality and integrity of SQL Server traffic are not assured against an active network attacker. Confidence is high for the configuration evidence; exploitability depends on network position and actual SQL Server connection use.

### Reconfirmed existing P0

`REPORTFORGE-SEC-001` remains **OPEN — Critical / P0** and is tracked in [issue #12](https://github.com/binesheb/dynamic-report-engine/issues/12). Current source still contains the deterministic Fernet fallback at `backend/main.py:11-14`, unauthenticated management/query routes, regex/keyword SQL screening at `backend/main.py:41-43`, and exception text returned to clients (for example `backend/main.py:73-80`). The Compose file still publishes `8000:8000` without an explicit loopback bind. No source fix or acceptance-test evidence was found.

### Quality, deployment and documentation gaps

- `.github/workflows/ci.yml` has good existing controls: `contents: read`, and checkout/setup-python actions pinned to full commit SHAs. It currently installs dependencies, runs `pip check` and compiles Python; no automated tests, SAST, SCA, secret scan, license review, SBOM or provenance generation is evidenced.
- `backend/requirements.txt` pins direct package versions, but no lockfile or generated dependency inventory was found. Transitive reproducibility and license inventory are therefore NOT ASSESSED.
- `Dockerfile` uses the mutable `python:3.12-slim` tag, does not declare a non-root user, and does not set a read-only filesystem policy. Compose persists `./data` and has no explicit loopback host binding.
- `UPDATE.md` provides manual commit-based rollback instructions, but does not establish a pre-update backup/restore gate or migration rollback. Existing data in `./data` requires a tested backup and restoration process.
- The API has no explicit statement timeout for the external SQL execution path in the inspected code. Result retrieval uses `fetchmany(1000)`, which limits row count but does not establish a response-byte ceiling. Treat query execution time/bytes and inbound request-size limits as NOT ASSESSED until bounded and tested.

### Updated release gates and priorities

1. **P0 / REPORTFORGE-SEC-001:** Complete authentication, deny-by-default authorization, high-entropy encryption-key provisioning, database-enforced read-only identities, dialect-aware single-statement validation, query time/row/byte limits, safe error responses and loopback/private ingress. Keep production credentials and customer/employee data out until all issue #12 acceptance criteria pass.
2. **P1 / REPORTFORGE-SEC-002:** Restore SQL Server certificate-chain and hostname validation; pass positive and negative TLS tests.
3. **P1:** Add unit, integration and negative authorization/query tests; static analysis, SCA, secret and license scans; SBOM and provenance where feasible.
4. **P1:** Pin the container base image by digest through a controlled update process; run as non-root and apply least-privilege filesystem/network settings.
5. **P1:** Establish and rehearse backup/restore for `./data` and a documented deployment rollback including data compatibility.
6. **P2:** Add explicit request-size, query-timeout and response-byte limits; verify resource-exhaustion behavior.

### Standards mapping

- NIST SSDF SP 800-218 v1.1 (final): PO.3, PO.5, PW.4, PW.5, PW.7, RV.1 and RV.2 as applicable. SP 800-218 Rev. 1 / SSDF 1.2 is still listed by NIST as an initial public draft (17 December 2025), not a final replacement.
- OWASP ASVS 5.0.0 Level 2 remains the provisional web/API target, subject to threat-model confirmation; apply relevant authentication, access-control, cryptography, validation, error-handling and data-protection requirements.
- CWE mappings: existing finding #12 includes CWE-306, CWE-321, CWE-798, CWE-862, CWE-89 and CWE-209. New `REPORTFORGE-SEC-002` maps to CWE-295 (improper certificate validation).
- SLSA/OpenSSF: improve reproducible builds, dependency provenance, SBOM and release attestations. CIS Docker Benchmark and applicable Python/container vendor guidance apply to deployment hardening.

These mappings are prioritization aids, not certification or a compliance assertion.

### Verification boundary

Repository metadata, recursive tree and listed text files were retrieved. No application build, unit/integration test, SCA, secret/license scan, container scan, runtime request, external database connection, TLS interception test, penetration test, backup restoration or production host/firewall inspection was performed. No code, credentials, database, deployment or infrastructure configuration was changed. No finding is marked VERIFIED. Reviewer: automated repository reassessment; independent human review and execution evidence remain outstanding.


## Deployment lifecycle review — 2026-12-25

DEPLOY-CONFIG-001: Compose previously did not pass documented REPORTFORGE_SECRET_KEY to container. Compose now requires and passes original persistent Fernet key; README distinguishes first install from existing-key recovery. Static/YAML validation only; migration/restore and startup using fixtures OPEN.

Status: FIXED—UNVERIFIED for runtime/code items until the acceptance tests pass; documentation changes and static checks only verified. Reviewer: automated maintenance. No production execution or destructive operations.

Verification evidence, 2026-12-25, code revision `dbd090dcef096619f4fcc9f4190d034618c77406`: Exact-code [CI #39](https://github.com/binesheb/dynamic-report-engine/actions/runs/51782601127) PASS (dependency installation/consistency and compile checks); Compose YAML parsed locally. Actual Compose launch with original persistent Fernet key and existing encrypted data remains pending.


### 2026-12-28 — REPORTFORGE-SEC-001 partial remediation

External database connection-test and query-execution error paths previously returned raw driver exceptions and skipped explicit engine disposal on failure. The patch returns generic HTTP 400 messages and disposes a created temporary engine in a finally block. Added mocked unit tests for connection/query success, query/connection failure, engine creation failure, row limits and exception detail suppression; CI now runs these tests in addition to syntax/dependency checks. No production database, network or deployment configuration, schema, credentials or query authorization was changed. Authentication/RBAC, database-enforced read-only roles, SQL validation, TLS and operational acceptance are still OPEN; this is not closure of issue #12.

### DRE-UPD-002 — distinguish successful update checks from unavailable release information (2026-12-31)

Base `3fddf377d2d5a3b6871a56e8bdafcf370e7109fa`. Existing README GitHub update checker and owner semantic versioning/usable update-access requirements. The checker previously returned installed version as latest for any failure (including an empty release channel), and the UI misrepresented that as up to date. Normalize numeric stable version tuples including short legacy tags, reject unsupported/draft/prerelease tags, distinguish available/no-newer/no-published-release/unavailable; retain current/latest/available fields and add explicit status (latest is null when no verified release). Close the HTTP response and preserve bounded network timeout and check-only behavior. The browser reports the actual outcome, including failed checks. Existing standing owner authorization; no new release, install, credentials, network exposure, SQL permissions or production deployment. Synthetic backend and actual browser-script tests plus existing CI; status IMPLEMENTED—VERIFICATION PENDING. Issue #12 and pending network-boundary PRs remain unaffected.

Verification — exact source `c7688c6f2e1ee0c394f146e1d0252342de5b2a80`, [CI 53021224606](https://github.com/binesheb/dynamic-report-engine/actions/runs/53021224606) PASS: all 11 tests (six new update checks including actual browser-script Node smoke for available/no-newer/no-release/unavailable/offline), dependency consistency and backend compilation passed. Synthetic response fixtures only; no external database, production service or release publication. VERIFIED SOURCE/CI for DRE-UPD-002. Existing auth/read-only/TLS and deployment gates remain OPEN.


### DRE-SEC-001B — local query error cleanup (2027-01-01)

Partial existing REPORTFORGE-SEC-001 remediation, in the local SQLite query path only: close the temporary connection on success and failure, and return a generic HTTP 400 for SQLite query/open errors rather than an unhandled driver exception. The established query filter, row bound, report payload, external query path and permission/storage behavior are unchanged. Three synthetic mock regressions cover success results and close, query failure and close, and database-open failure without raw driver detail.

Exact code `d7b70a2885be5c2dd895f96302372742ccb9c4a5`, [CI 53155519721](https://github.com/binesheb/dynamic-report-engine/actions/runs/53155519721) PASS: all 14 tests, including these three, backend compilation and dependency consistency. No production data, external connections, credentials, deployment or release. This does not close issue #12 or authorize real use; authentication/RBAC, read-only identity, SQL validation, TLS, network boundary and operational gates remain open.
