# QA Timeline and Approval Gates

This is a sample planning baseline, not a fixed promise. Actual duration depends on scope, requirements quality, environment readiness, integrations, test data, defect turnaround and release cadence. Confirm dates and owners with the client before committing.

## Example: 10-business-day QA cycle

| Day | Phase | Activities | Exit / evidence |
|---|---|---|---|
| 1 | Discovery and kickoff | Scope, users, architecture, risks, dependencies, access | Scope and assumptions agreed |
| 2 | Strategy and planning | Test levels, environments, estimate, entry/exit criteria | Test plan reviewed |
| 3–4 | Test design | Cases, data, traceability, review | Critical scenarios approved |
| 4–6 | Automation and setup | Framework/configuration, smoke suite, CI wiring | Smoke checks and setup evidence |
| 5–7 | Functional execution | Manual, API, UI, DB and exploratory checks | Execution log and defects |
| 7–8 | Defect triage and fix verification | Triage, retest, targeted regression | Defect status and retest evidence |
| 9 | Regression and risk review | Critical path regression, coverage gap review | Exit criteria assessment |
| 10 | Reporting and sign-off | QA report, residual risks, stakeholder decision | QA recommendation and recorded go/no-go |

Phases can overlap. This example assumes a reasonably available environment and timely engineering responses. It does not guarantee all automation or non-functional testing can be delivered in ten days.

## Required gates

### Gate 0 — Ready to start
- Scope, owners, access and dependencies confirmed.
- Requirements and acceptance criteria available.
- Test environment and data plan agreed.
- No unresolved blocker prevents meaningful test design.

### Gate 1 — Test design approved
- Critical requirements mapped to test cases.
- Positive, negative and boundary scenarios reviewed.
- Priorities, data and expected results defined.
- Open requirement questions have owners.

### Gate 2 — Ready for execution
- Target build deployed and identified.
- Environment health and test accounts verified.
- Smoke checks pass or known blockers are recorded.
- Defect workflow and evidence storage are available.

### Gate 3 — Exit criteria assessed
- Agreed critical tests executed.
- No open release-blocking defects, or explicit risk acceptance exists.
- Failed and blocked tests have owners and impact statements.
- Regression and non-functional scope reported accurately.
- Missing evidence is not treated as a pass.

### Gate 4 — Release decision
- QA recommendation issued with evidence.
- Product/release owner records Go / Go with accepted risks / No-Go.
- Accepted risks have named owners and follow-up dates.
- Decision, approver and timestamp are retained.

## Defect response targets — proposal only
Agree targets in the statement of work or project policy. Example triage targets:
- Critical: acknowledge immediately during agreed support hours; same-day triage.
- High: triage within one business day.
- Medium: triage within two business days.
- Low: triage during planned backlog review.

These are response/triage targets, not guaranteed fix times. Fix ETA belongs to the engineering owner and depends on root cause and release constraints.

## Status and escalation cadence
- Daily update: completed, planned, execution status, blockers, risks and decisions needed.
- Defect triage: daily during active test cycles, or as agreed.
- Milestone report: at end of test design, execution and regression.
- Escalate immediately for critical data loss/security exposure, release-blocking failure or a dependency threatening the agreed milestone.
