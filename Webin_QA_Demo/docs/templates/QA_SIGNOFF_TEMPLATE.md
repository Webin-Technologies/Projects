# QA Sign-off and Release Recommendation

## 1. Release identification
- **Project / Product:** [name]
- **Release / Build:** [version]
- **Commit / Artifact ID:** [SHA or build link]
- **Environment:** [QA / UAT / Staging]
- **Test period:** [start and end, timezone]
- **Sign-off date:** [date and timezone]

## 2. Scope and coverage
- **In scope:** [features, platforms, integrations]
- **Out of scope:** [explicit exclusions]
- **Requirements planned / covered:** [counts and IDs]
- **Test cases designed / executed:** [counts]
- **Execution status:** Passed [n] / Failed [n] / Blocked [n] / Skipped [n] / Not Run [n]
- **Pass rate:** [calculate only over executed tests; state formula]
- **Automation coverage:** [definition and measured value, if available]

## 3. Defect position
| Severity | Open | Fixed and retested | Deferred / Accepted |
|---|---:|---:|---:|
| Critical | | | |
| High | | | |
| Medium | | | |
| Low | | | |

List release-blocking defects and links: [IDs and evidence].

## 4. Non-functional and platform coverage
- Performance: [workload, environment, results, thresholds, or Not Run]
- Security: [scope, evidence, or Not Run]
- Accessibility: [scope, evidence, or Not Run]
- Browser / device matrix: [tested combinations]
- Data migration / backup / recovery: [scope, evidence, or Not Run]

## 5. Risks, limitations and dependencies
[List residual risks, untested areas, environment constraints, known flaky tests, third-party dependencies and mitigation.]

## 6. QA recommendation
Select one:
- [ ] **Ready** — agreed exit criteria met and no unacceptable known risk.
- [ ] **Ready with accepted risks** — residual risks below are explicitly accepted by the accountable owner.
- [ ] **Not ready** — release-blocking defects, missing critical coverage or insufficient evidence remain.

**QA rationale:** [evidence-based explanation]

## 7. Acceptance and approvals
| Role | Name | Decision | Comments / accepted risks | Date / timezone |
|---|---|---|---|---|
| QA Lead | | Recommend / Not recommend | | |
| Engineering Lead | | Accept / Reject | | |
| Product Owner | | Accept / Reject | | |
| Release Manager / Business Owner | | Approve / Reject | | |

**Important:** QA provides an evidence-based recommendation. The authorized product/release owner owns the final go/no-go decision. Silence or an unacknowledged email is not approval unless the contract or governance policy explicitly defines it that way.
