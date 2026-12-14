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


## Network containment mitigation in review branch

- `docker-compose.yml` now binds the host API port to `127.0.0.1` by default.
- This reduces direct network exposure but does not add authentication/RBAC or database-enforced read-only execution.
- The P0 blocker remains OPEN: https://github.com/binesheb/dynamic-report-engine/issues/12
- Status: FIXED—UNVERIFIED until Compose configuration and external reachability are tested.

- Added CI verification that the ReportForge API host binding remains loopback-only. Awaiting CI execution.
