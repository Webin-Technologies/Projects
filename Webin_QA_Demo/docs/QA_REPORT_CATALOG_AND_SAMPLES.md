# QA Report Catalogue and Sample Report Views

> **Sample data notice:** All project names, counts, timings, endpoints, defects and outcomes below are illustrative placeholders for demonstrating report design. They are not actual test results, benchmarks or client outcomes. Replace them only with artifacts from an authorized execution.

## 1. Standard report header

Every report should show:

| Field | Example |
|---|---|
| Project / release | Demo Store / Release 1.4 (illustrative) |
| Build | build-2026.12.01-demo |
| Environment | QA |
| Execution window | 01 Dec 2026, 10:00–12:00 IST |
| Prepared by | Webin QA |
| Source | JUnit XML / Playwright report / JMeter JTL / SQL output / manual execution log |
| Data classification | Synthetic demonstration data |
| Report status | SAMPLE — NOT AN EXECUTION RECORD |

## 2. Executive functional QA report

### Summary dashboard (illustrative only)

| Metric | Sample value | Meaning |
|---|---:|---|
| Planned cases | 40 | In-scope designed cases |
| Passed | 27 | Verified pass |
| Failed | 5 | Actual result differs from expected |
| Blocked | 3 | Cannot execute due to dependency |
| Not run | 5 | Not attempted |
| Executed | 32 | Passed + failed |
| Pass rate | 84.4% | 27 / 32 executed |
| Execution completion | 80.0% | 32 / 40 planned |

### Functional suite breakdown

| Suite | Planned | Pass | Fail | Blocked | Not run |
|---|---:|---:|---:|---:|---:|
| Authentication | 8 | 7 | 1 | 0 | 0 |
| Product catalogue | 10 | 8 | 1 | 1 | 0 |
| Cart and checkout | 12 | 7 | 2 | 1 | 2 |
| Order history | 5 | 3 | 1 | 1 | 0 |
| Accessibility / UX review | 5 | 2 | 0 | 0 | 3 |
| **Total** | **40** | **27** | **5** | **3** | **5** |

### Defect summary

| Severity | Open | Fixed / awaiting retest | Closed |
|---|---:|---:|---:|
| Critical | 0 | 0 | 0 |
| High | 1 | 1 | 1 |
| Medium | 2 | 0 | 2 |
| Low | 1 | 0 | 1 |

**Recommendation:** SAMPLE ONLY — no release recommendation can be made from illustrative data. In a real report, state Ready / Ready with accepted risks / Not ready and list the exact open risks and approver.

## 3. UI automation report

| Run | Browser | Build | Total | Passed | Failed | Skipped | Duration |
|---|---|---|---:|---:|---:|---:|---:|
| UI-SAMPLE-001 | Chromium | build-2026.12.01-demo | 24 | 21 | 2 | 1 | 4m 32s |

### Test-level detail

| Test ID | Test | Result | Duration | Evidence |
|---|---|---|---:|---|
| UI-001 | Login with valid user | PASS (sample) | 4.2s | ui-001.png |
| UI-002 | Invalid password validation | PASS (sample) | 2.8s | ui-002.png |
| UI-003 | Add product to cart | FAIL (sample) | 5.1s | ui-003-trace.zip |
| UI-004 | Checkout validation | SKIPPED (sample) | — | Dependency: UI-003 |

Attach Playwright HTML report, trace, screenshot, browser console and network evidence as applicable. Selenium runs should include JUnit XML and browser/driver details. Report retries separately; a test that passes only after retry should remain visible as a stability signal.

## 4. API test report

| Test ID | Method | Endpoint | Expected | Actual | Result |
|---|---|---|---|---|---|
| API-001 | GET | /api/products | 200 + valid product schema | 200 + schema valid | PASS (sample) |
| API-002 | GET | /api/products/99999 | 404 | 404 | PASS (sample) |
| API-003 | POST | /api/cart | 201 + item created | 500 | FAIL (sample) |
| API-004 | POST | /api/auth/login | 401 for invalid credentials | 401 | PASS (sample) |

### API quality dimensions

- HTTP status and response headers.
- Response body assertions and schema/contract validation.
- Authentication, authorization and role boundaries.
- Positive, negative, boundary and malformed input cases.
- Idempotency, pagination, filtering and rate-limit behaviour where applicable.
- Response time under the agreed test conditions.
- Sensitive data masking in request/response evidence.

Do not expose tokens, passwords, session cookies or personal data in reports.

## 5. Performance test report

### Workload definition

| Parameter | Illustrative value |
|---|---|
| Test type | Load test |
| Virtual users | 100 |
| Ramp-up | 5 minutes |
| Steady duration | 15 minutes |
| Scenario mix | Browse 60%, search 25%, checkout 15% |
| Environment | Dedicated QA performance environment |
| Thresholds | Must be agreed before run |

### Results (illustrative only)

| Metric | Sample result | Agreed threshold | Status |
|---|---:|---:|---|
| Throughput | 42 requests/sec | ≥ 35 req/sec | PASS (sample) |
| p50 response | 180 ms | ≤ 300 ms | PASS (sample) |
| p90 response | 420 ms | ≤ 600 ms | PASS (sample) |
| p95 response | 610 ms | ≤ 700 ms | PASS (sample) |
| p99 response | 1,250 ms | ≤ 1,000 ms | FAIL (sample) |
| Error rate | 0.8% | ≤ 1.0% | PASS (sample) |

A performance report must also include response-time distribution, throughput over time, errors by sampler/endpoint, active users, resource utilization (CPU, memory, disk, network, DB pools), bottleneck analysis and test limitations. Attach JMeter JTL and HTML dashboard. Never publish these illustrative figures as measured system performance.

## 6. Database test report

| Check ID | Object / area | Validation | Expected | Sample result |
|---|---|---|---|---|
| DB-001 | users.email | Unique constraint | Duplicate rejected | PASS (sample) |
| DB-002 | orders.user_id | Foreign key integrity | Orphan rejected | PASS (sample) |
| DB-003 | orders.total | Business rule | Total equals line sum | FAIL (sample) |
| DB-004 | transaction | Rollback | Failed transaction leaves no partial write | PASS (sample) |

Include DB engine/version, schema revision, test data setup, SQL or JDBC test identifier, expected/actual row counts, execution time, transaction handling, cleanup and masked query output. For performance-sensitive SQL, capture explain plan and resource context where agreed.

## 7. Mobile test report

| Test ID | Device / OS | Area | Result | Evidence |
|---|---|---|---|---|
| MOB-001 | Pixel emulator / Android 15 | Install and launch | PASS (sample) | mob-001.png |
| MOB-002 | Pixel emulator / Android 15 | Login and session | PASS (sample) | mob-002.mp4 |
| MOB-003 | Samsung device / Android 14 | Network interruption | FAIL (sample) | mob-003-logcat.txt |
| MOB-004 | iPhone / iOS 18 | Manual layout checklist | NOT RUN (sample) | — |

A real mobile report should state app package/version, device model, OS version, screen size, orientation, network, install source, permissions, notifications, interruptions, crash/ANR, battery/resource observations and logs. This repository's Android Appium starter is a session smoke test, not comprehensive app-specific automation; iOS coverage is a manual checklist unless an app and automation setup are supplied.

## 8. Automation regression report

| Run ID | Trigger | Branch / commit | Suite | Passed | Failed | Skipped | Duration |
|---|---|---|---|---:|---:|---:|---:|
| REG-SAMPLE-004 | Scheduled nightly | main / abc1234 | Smoke + regression | 86 | 3 | 2 | 18m 40s |

### Failure classification (illustrative)

| Category | Count | Next action |
|---|---:|---|
| Product defect | 1 | Raise / link defect and notify owner |
| Automation script issue | 1 | Fix script, review and rerun |
| Environment / infrastructure | 1 | Restore environment and rerun with reason |
| Test data issue | 0 | — |

A regression report should show trend against previous comparable runs, flaky tests, quarantined tests, rerun policy, commit/build, environment, artifacts and ownership. Never hide initial failures because a retry later passed.

## 9. Defect report example

**DEMO-DEF-001 — Illustrative only**

| Field | Sample |
|---|---|
| Summary | Cart total does not update after quantity change |
| Environment / build | QA / build-2026.12.01-demo |
| Severity / priority | Major / High |
| Reproducibility | 5/5 |
| Preconditions | Product is already in cart |
| Steps | Open cart → change quantity from 1 to 2 → observe total |
| Expected | Total recalculated for quantity 2 |
| Actual | Previous total remains displayed |
| Evidence | EV-UI-003 screenshot and trace (placeholder) |
| Owner / status | Developer team / Awaiting fix (sample) |
| Retest | Pending; do not close until verified on a named fixed build |

## 10. Manual QA sign-off example

| Item | Sample statement |
|---|---|
| Scope | Authentication, catalogue, cart and order history |
| Exclusions | Third-party payment provider certification |
| Execution | 32 of 40 cases executed (illustrative) |
| Open risk | One high-priority defect remains (illustrative) |
| Recommendation | Not ready (illustrative only) |
| QA approver | [Name / date] |
| Product approver | [Name / date] |
| Release owner decision | [Go / No-Go / date] |

## 11. Automation sign-off checklist

| Check | Acceptance evidence |
|---|---|
| Scope mapped | Candidate list links to requirements and manual cases |
| Code reviewed | Pull request and reviewer record |
| Stable setup | Documented environment, test data and cleanup |
| Results reproducible | Run ID and raw output |
| Diagnostics usable | Logs, screenshots, traces and failure details |
| Secrets protected | Secret store / masked output; no credentials committed |
| CI integrated | Workflow trigger and artifact retention verified |
| Known limitations | Documented exclusions, flaky/quarantined tests and dependencies |
| Ownership assigned | Named maintenance owner and review cadence |

## 12. Report delivery checklist

- [ ] Executive summary and release context
- [ ] Scope, exclusions, build, environment and execution window
- [ ] Requirement-to-test traceability
- [ ] Suite and test-level results with denominator definitions
- [ ] Defect register with severity, priority, owner and disposition
- [ ] Evidence index and raw artifact links
- [ ] Performance workload and threshold definition, where applicable
- [ ] Mobile device/OS matrix, where applicable
- [ ] Risks, assumptions, blockers and not-run items
- [ ] QA recommendation and formal client decision
- [ ] Prepared-by, reviewed-by, approval date and report version
