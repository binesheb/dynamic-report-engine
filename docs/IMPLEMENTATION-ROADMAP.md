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
