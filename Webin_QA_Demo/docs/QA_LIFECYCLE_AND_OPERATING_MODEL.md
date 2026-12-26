# End-to-End QA Lifecycle and Operating Model

> **Purpose:** Show how Webin Technologies can own the quality lifecycle from initial discovery through continuous automation maintenance. This is a delivery model and synthetic portfolio example, not evidence of a completed client engagement.

## 1. Lifecycle at a glance

```mermaid
flowchart TD
 A[Requirement intake and discovery] --> B[Clarification, scope and acceptance criteria]
 B --> C[User stories and Definition of Ready]
 C --> D[QA strategy, estimation and risk assessment]
 D --> E[Test scenarios and traceability]
 E --> F[Detailed test cases and test data]
 F --> G[Environment and build readiness]
 G --> H[Manual functional execution]
 H --> I{Defect found?}
 I -- Yes --> J[Log defect with reproducible evidence]
 J --> K[Developer triage, fix and build]
 K --> L[Retest]
 L --> M{Fix verified?}
 M -- No --> J
 M -- Yes --> N[Close defect and run impact-based regression]
 I -- No --> O[Complete execution and review coverage]
 N --> O
 O --> P[Functional QA report and QA recommendation]
 P --> Q[Manual QA sign-off]
 Q --> R[Automation suitability assessment]
 R --> S[Automation scope and framework design]
 S --> T[Develop and peer-review scripts]
 T --> U[Execute in target environments and CI]
 U --> V[Automation results and triage]
 V --> W[Automation sign-off]
 W --> X[Version, monitor and maintain scripts]
 X --> Y[Scheduled / change-triggered regression]
 Y --> V
```

## 2. Delivery phases, activities and outputs

| # | Phase | What Webin does | Client-visible output / evidence | Exit condition |
|---:|---|---|---|---|
| 1 | Requirement intake | Meet stakeholders, understand business goals, users, workflows, integrations, constraints and release dates | Kickoff notes, requirement register, open-question log | Stakeholders and scope identified |
| 2 | Requirement clarification | Resolve ambiguity, define positive/negative paths, business rules, exceptions and non-functional needs | Clarification log, assumptions and decisions | Critical questions answered or risks accepted |
| 3 | User stories | Review stories, define acceptance criteria, examples and Definition of Ready | Story-to-acceptance-criteria mapping | Stories are testable and agreed |
| 4 | QA strategy | Select test levels, types, environments, tools, roles, estimates, dependencies and risks | Test strategy, effort estimate, test plan, RACI | Plan and scope approved |
| 5 | Test scenarios | Derive end-to-end, boundary, negative, integration and role-based scenarios | Scenario matrix and requirement traceability | In-scope requirements have coverage |
| 6 | Detailed test cases | Write preconditions, data, numbered steps, expected results, priority and automation candidacy | Detailed test case sheet, test data catalogue | Cases reviewed and ready |
| 7 | Readiness | Validate build, environment, access, configuration, test data, integrations and observability | Environment readiness checklist, build/version record | Entry criteria met or blocker recorded |
| 8 | Manual execution | Execute cases, capture actual result, status, timestamps and evidence | Execution log, screenshots, recordings, API payloads, SQL output | Planned manual cycle completed or exceptions agreed |
| 9 | Defect management | Reproduce, classify, assess impact, log, triage with developer and track fix | Defect ticket, severity/priority, evidence, owner and target | Defect disposition agreed |
| 10 | Retest and regression | Verify fix on a stated build; run impacted and risk-based regression | Retest evidence, regression results, defect state history | Fix verified; related areas acceptable |
| 11 | Functional reporting | Reconcile execution, blocked/not-run cases, defects, risks and coverage | Functional QA report and traceability snapshot | Results reviewed with stakeholders |
| 12 | Manual sign-off | Recommend Ready / Ready with accepted risks / Not ready | QA sign-off with scope, exclusions, residual risks and approvals | Authorized release owner records Go/No-Go |
| 13 | Automation assessment | Rank candidates by repeatability, stability, business risk, execution frequency and ROI | Automation candidate matrix and roadmap | Scope and priority agreed |
| 14 | Automation design | Define framework, layers, fixtures, test data, secrets, environments, tagging and reporting | Framework design, coding standards, CI plan | Design review passed |
| 15 | Script development | Implement UI, API, DB and other agreed automation; code review and maintainability checks | Version-controlled scripts, review record | Scripts meet acceptance criteria |
| 16 | Automation execution | Run locally/CI against agreed build and environment; preserve logs and machine-readable results | Run ID, JUnit/XML, Playwright report, API results, DB output | Run completed or failures classified |
| 17 | Automation triage | Separate product defects from script, data, environment and infrastructure failures | Failure analysis, linked defects, rerun rationale | Every failure has disposition |
| 18 | Automation reporting and sign-off | Report coverage, stability, results, exclusions and known limitations | Automation report and acceptance record | Agreed suite accepted for operational use |
| 19 | Maintenance | Update selectors, contracts, test data, dependencies and scripts as product changes | Change log, review and maintenance backlog | Suite remains aligned to product |
| 20 | Continuous regression | Trigger scheduled, release, pull-request or risk-based suites | Trend report, run history, alerts and release regression summary | Results reviewed for each agreed cycle |
| 21 | Release and post-release | Support release decision; perform smoke/production verification where authorized | Release QA summary, post-release smoke evidence, lessons learned | Handover and follow-up actions complete |

## 3. Governance and ownership

| Activity | Webin QA | Client Product / Business | Client Engineering | Release owner |
|---|---|---|---|---|
| Requirements and acceptance criteria | Facilitate and challenge testability | Accountable for business meaning | Consulted for feasibility | Informed |
| QA strategy and estimates | Own and propose | Approve scope/priorities | Consulted | Informed |
| Test design and execution | Own | Clarify expected behaviour | Support environment and data | Informed |
| Defect triage and fix | Reproduce, evidence, retest | Prioritize business impact | Own technical investigation/fix | Informed |
| QA recommendation | Own evidence-based recommendation | Accept business risks | Confirm technical status | Decide release Go/No-Go |
| Automation suite | Design, build, execute, maintain per contract | Prioritize business-critical flows | Support interfaces and pipeline | Informed |
| Production release | Support agreed checks | Business acceptance | Deploy and operate | Accountable |

**Important:** QA sign-off is a quality recommendation based on stated scope and evidence. It is not a substitute for the client's authorized release owner's Go/No-Go decision. No response or silence is not approval unless the contract/governance explicitly defines it that way.

## 4. Entry and exit gates

| Gate | Before proceeding | Evidence required | Decision |
|---|---|---|---|
| G0 — Discovery complete | Scope, stakeholders, dependencies and objectives understood | Kickoff record, requirement register | Start planning |
| G1 — Test design ready | Stories testable; scenarios and cases reviewed | Acceptance criteria, traceability, reviewed cases | Begin execution preparation |
| G2 — Execution ready | Build/environment/data/access available; smoke check acceptable | Readiness checklist, build ID, smoke result | Start formal execution |
| G3 — Manual cycle complete | Results reconciled; defects triaged; retests done or exceptions documented | Execution summary, defect register, regression evidence | Issue QA recommendation |
| G4 — Manual release decision | Risks and exclusions visible; approvers identified | QA sign-off record | Client release owner decides |
| G5 — Automation accepted | Candidate scope, scripts, evidence, known limitations and run process reviewed | Code review, run results, automation report | Put suite into operation |
| G6 — Regression cycle complete | Agreed suite executed and failures classified | Run ID, results, failure analysis | Publish regression status |

## 5. Test case and traceability chain

A single requirement should be traceable across the complete lifecycle:

| Requirement | User story | Acceptance criterion | Scenario | Test case | Execution | Defect | Retest | Automation |
|---|---|---|---|---|---|---|---|---|
| REQ-001 | US-001 | AC-001 | TS-001 | TC-001 | EX-001 | DEF-001 (illustrative) | RT-001 | AUTO-001 |
| REQ-002 | US-002 | AC-002 | TS-002 | TC-002 | EX-002 | — | — | AUTO-002 |

Use stable IDs. A defect should link to the failing execution and evidence; an automation test should link back to the requirement and manual case where practical.

## 6. Defect lifecycle

```mermaid
stateDiagram-v2
 [*] --> New
 New --> Triaged
 Triaged --> Assigned
 Assigned --> InProgress
 InProgress --> Fixed
 Fixed --> ReadyForRetest
 ReadyForRetest --> Retesting
 Retesting --> Closed: Fix verified
 Retesting --> Reopened: Still reproducible
 Reopened --> Assigned
 Triaged --> Rejected: Not a defect / expected behaviour
 Triaged --> Deferred: Accepted for later
 Deferred --> Triaged: Reconsidered
```

Every defect should include a concise title, environment/build, preconditions, test data (masked), exact steps, expected and actual results, reproducibility, severity, priority, business impact, evidence, owner, status and retest outcome. Severity describes impact; priority describes urgency/order of work.

## 7. Automation selection and operating model

Do not automate every manual case. Prioritize cases that are:
- Repeated frequently (smoke, regression, release validation).
- Business critical or high risk.
- Deterministic with stable expected outcomes.
- Data/setup can be controlled and reset.
- Cost-effective to automate and maintain.

Keep exploratory testing, subjective UX review, unstable one-off checks and scenarios requiring human judgement manual unless there is a clear automation strategy.

| Candidate score | Suggested interpretation |
|---|---|
| High | Automate early: critical, repeatable, stable and frequent |
| Medium | Automate after core framework and data strategy are stable |
| Low | Keep manual or revisit when frequency/stability changes |

Automation acceptance should include reliable setup/teardown, clear assertions, isolated test data, deterministic waits, readable diagnostics, secure secrets, code review, tagged execution, machine-readable output and documented ownership.

## 8. Reporting pack

A client engagement should have a consistent report pack. Each report must state project, release/build, environment, execution window, scope, exclusions, source artifacts, prepared-by and generated-at.

| Report | Minimum contents |
|---|---|
| Functional / manual | Planned, executed, passed, failed, blocked, not run; pass rate denominator; requirement coverage; defect summary; risks and recommendation |
| UI automation | Run/build/browser, suite and test-level results, duration, retries, screenshots, traces, console/network errors, flaky tests |
| API | Endpoint/method, status code, assertions, response time, schema/contract checks, negative/security checks, request/response evidence with secrets masked |
| Performance | Workload profile, environment, concurrency, ramp-up, duration, throughput, p50/p90/p95/p99 latency, error rate, resource metrics, thresholds and bottlenecks |
| Database | DB/version, schema/object, query/check, expected vs actual, constraint/integrity results, execution time, transaction/rollback and data cleanup evidence |
| Mobile | App/build, OS/device/model/resolution, network, install/launch/session, functional results, crash/ANR, logs, screenshots/video, permission and interruption coverage |
| Automation regression | Run ID, trigger, branch/commit, environment, suite totals, pass/fail/skip, duration, failure classification, trend, defects and release risk |
| Defect | Repro steps, severity/priority, evidence, developer owner, fix build, retest and closure |
| Sign-off | Scope, exclusions, evidence links, open defects, accepted risks, recommendation, named approvals and timestamp |

## 9. Status and metric definitions

- **Pass rate:** Passed / (Passed + Failed) for executed tests. State the denominator; do not count blocked or not-run tests as passed.
- **Execution completion:** Executed / Planned. Define whether blocked cases count as attempted; report blocked separately.
- **Requirement coverage:** Requirements with at least one mapped test / total in-scope requirements.
- **Defect density:** Use only when a meaningful denominator (e.g., size or tested scope) is agreed; otherwise report raw defect counts by severity.
- **Automation coverage:** State the denominator (e.g., eligible regression cases), not just number of scripts.
- **Flaky rate:** Tests with inconsistent outcomes across comparable reruns / tests rerun; specify the observation window.
- **Performance thresholds:** Must be agreed before execution and tied to workload and environment.

## 10. Evidence, security and auditability

- Use unique Evidence IDs and link them to test cases, executions and defects.
- Capture timestamps with timezone, build, environment and device/browser.
- Mask credentials, tokens, personal data and sensitive payloads before sharing.
- Store evidence in client-approved access-controlled locations; agree retention and deletion.
- Preserve raw machine-readable artifacts alongside summary reports.
- Never change a failed result to passed without a recorded retest and evidence.
- Distinguish product defect, automation defect, test-data issue, environment issue and infrastructure issue.

## 11. Delivery cadence example

The schedule below is an illustrative baseline for a small, bounded release. Actual dates and effort depend on scope, integrations, environments, data, team availability and defect turnaround.

| Workstream | Illustrative window | Parallelism / dependency |
|---|---|---|
| Discovery, stories, acceptance criteria | Day 1–2 | Stakeholder availability |
| Strategy, estimate, risk and test plan | Day 2–3 | Scope baseline |
| Scenarios, cases, data and traceability | Day 3–5 | Story readiness |
| Environment/build readiness | Day 4–5 | Client engineering |
| Manual execution | Day 6–8 | Build and test data ready |
| Defect triage, fixes and retest | Day 7–9 | Developer turnaround; iterative |
| Regression, reporting and manual sign-off | Day 9–10 | Critical defects dispositioned |
| Automation candidate review and design | Parallel / next sprint | Stable cases and scope |
| Script build and review | Sprint-based | Framework and environment |
| Automation run, report and sign-off | After implementation | CI/device/DB/load infrastructure |
| Maintenance and recurring regression | Ongoing | Product change and agreed cadence |

Do not promise that every engagement fits ten days. Re-estimate after discovery and communicate assumptions and dependencies.

## 12. Client communication rhythm

| Touchpoint | Typical content |
|---|---|
| Kickoff | Goals, scope, roles, risks, dependencies, timeline |
| Daily update | Completed, planned, blockers, new defects, decisions needed |
| Defect triage | Reproduction, severity/priority, owner, target build, retest status |
| Milestone review | Coverage, execution, defect trends, risks, forecast |
| Sign-off meeting | Evidence, exclusions, residual risks, recommendation and decision |
| Automation handover | Run instructions, pipeline trigger, reports, known limitations, ownership |
| Regression review | Run health, new failures, flaky tests, maintenance backlog |

## 13. Definition of complete QA ownership

A delivery is not complete merely because scripts exist. Completion means the agreed scope is traceable, execution evidence is reviewable, defects have dispositions, risks/exclusions are visible, reports are reconciled, approvals are recorded, automation is maintainable and the client knows how to run and interpret the regression suite.
