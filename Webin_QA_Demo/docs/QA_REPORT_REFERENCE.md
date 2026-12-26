# QA Report Reference — What the Client Receives

This guide defines the structure and evidence expected in each report. It intentionally uses blank fields instead of invented execution metrics. The report generator creates files from supplied artifacts; only a completed, reviewed run can populate actual results.

## Common report header

Every report should identify:
- Client/project and release
- Build/version and commit
- Environment, OS and relevant browser/device/database versions
- Execution start/end time and timezone
- Test scope, exclusions and test-data classification
- Tool/version and source artifact names
- Prepared by, reviewed by and report version

## 1. Functional / manual QA report

| Section | What the client sees |
|---|---|
| Executive summary | Overall quality position and concise recommendation |
| Scope and coverage | In-scope requirements, excluded areas and requirement coverage |
| Execution summary | Planned, passed, failed, blocked, skipped and not-run counts |
| Test details | Test case ID, expected/actual result, status, executor and evidence link |
| Defect summary | ID, title, severity, priority, owner, status and retest |
| Risks and blockers | Impact, owner, mitigation and decision needed |
| QA recommendation | Ready / Ready with accepted risks / Not ready, with rationale |

Pass rate must state its denominator and be calculated only from executed tests. Blocked and not-run tests are never passes.

## 2. UI automation report

| Section | Required detail |
|---|---|
| Run context | Build, commit, environment, browser/version, viewport and run ID |
| Suite summary | Total, passed, failed, skipped, retries and duration |
| Test-level results | Test ID/name, status, duration, error summary |
| Diagnostics | Screenshot, trace, browser console and relevant network details |
| Stability | Flaky/retried tests, quarantined tests and failure classification |
| Follow-up | Linked product defects or automation/environment issues |

Attach Playwright HTML report and JUnit XML. For Selenium attach JUnit XML, browser/driver details and relevant screenshots/logs.

## 3. API test report

| Section | Required detail |
|---|---|
| Endpoint coverage | Method, endpoint, requirement and test case IDs |
| Contract checks | Status, headers, schema and response assertions |
| Functional checks | Positive, negative, boundary, auth/role and validation cases as scoped |
| Timing | Response-time observations under stated conditions |
| Evidence | Sanitized request/response, correlation ID and raw result |
| Defects | Linked defect, impact, reproducibility and retest |

Never expose tokens, passwords, session cookies or personal data.

## 4. Performance test report

| Section | Required detail |
|---|---|
| Workload | Test type, scenario mix, virtual users, ramp-up, duration and pacing |
| Environment | Host sizing, application version, network and database context |
| Thresholds | Agreed response-time, throughput and error-rate targets |
| Results | Samples, throughput, p50/p90/p95/p99, min/max/average latency and error rate |
| Resources | CPU, memory, disk, network, connection pools and other available telemetry |
| Analysis | Bottlenecks, saturation, anomalies, limitations and recommendations |

Attach the raw JMeter JTL and HTML dashboard. Results describe only the tested environment and workload; they are not automatically production capacity or an SLA.

## 5. Database test report

| Section | Required detail |
|---|---|
| Database context | Engine/version, schema revision and environment |
| Coverage | Tables, constraints, keys, relationships and business rules |
| Test-level result | SQL/JDBC check ID, expected/actual rows or values, status and duration |
| Transaction behaviour | Commit/rollback, cleanup and isolation assumptions |
| Evidence | Sanitized SQL reference and relevant output |
| Defects | Data integrity impact, affected objects and retest result |

## 6. Mobile test report

| Section | Required detail |
|---|---|
| Device matrix | Device model, OS version, screen size and orientation |
| App/browser | App build or browser version, install source and network |
| Coverage | Install/launch, core flows, interruptions, permissions, navigation and accessibility as scoped |
| Results | Test ID, status, duration and actual outcome |
| Diagnostics | Screenshots, video, crash/ANR and device logs |
| Limitations | Devices/OS combinations not tested and reason |

This repository's Android Appium starter checks session/device connectivity using a system app. It is not full application-specific mobile automation. iOS coverage is manual checklist only.

## 7. Automation regression report

| Section | Required detail |
|---|---|
| Trigger | Pull request, commit, scheduled run or release |
| Run context | Run ID, branch, commit, build, environment and suite tags |
| Results | Total, passed, failed, skipped, retries and duration |
| Failure analysis | Product defect, script issue, test data, environment or infrastructure |
| Trend | Comparable prior runs, flaky tests and quarantined tests |
| Release impact | Critical path coverage, risks and recommended next action |

Do not suppress initial failures because a retry passed. Show retries and the final disposition separately.

## 8. Defect report and proof

A defect record should contain:
- Unique ID, concise title and linked requirement/test case/execution
- Build, environment, browser/device and timestamp
- Preconditions, sanitized test data and exact reproduction steps
- Expected versus actual result
- Severity, priority, reproducibility and business impact
- Evidence IDs and links
- Developer owner, status, target fix build and retest outcome

Close only after a retest on a named build confirms the expected result. Otherwise reopen with new evidence.

## 9. Manual QA sign-off

The sign-off should include scope, exclusions, coverage, execution counts, open defects, non-functional coverage, risks, limitations and QA recommendation. Record QA, Engineering, Product and Release Owner decisions with names and timestamps. QA recommends; the authorized release owner decides Go/No-Go.

## 10. Automation sign-off

Confirm candidate scope, requirement/test mapping, code review, environment and test-data setup, reliable assertions, diagnostics, secrets handling, CI trigger, raw artifacts, known limitations, maintenance owner and operating instructions.

## 11. Report-generation outputs

The report generator in `reports/generate_reports.py` is designed to produce:
- Individual suite reports in Word, PDF and Excel
- Consolidated Word, PDF and Excel reports
- Summary JSON and test-level details
- Performance metrics only when a real JMeter JTL is supplied

See [Reporting Guide](../reports/README.md) for input formats and commands. Validate generated output against source artifacts before client delivery. A generated report is not proof that a test ran correctly.
