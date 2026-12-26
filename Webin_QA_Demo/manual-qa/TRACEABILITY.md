# Requirements Traceability Matrix

> Designed coverage is not execution evidence. Populate execution status and evidence only after tests run.

| Requirement | Test cases | Discipline | Coverage intent |
|---|---|---|---|
| REQ-001 Landing page | TC-001 | Manual / UI | Page content and rendering |
| REQ-002 Catalogue | TC-002, TC-003, TC-004, TC-020, TC-021 | API / UI | API contract, product rendering, UI/API consistency and malformed/unsupported request handling |
| REQ-003 Product lookup | TC-007, TC-008 | API | Existing and unknown product identifiers |
| REQ-004 Add to cart | TC-005, TC-006 | Functional / Accessibility | Confirmation and keyboard activation |
| REQ-005 Product creation | TC-009 | API | Valid product creation and read-back |
| REQ-006 Input validation | TC-010, TC-011, TC-012, TC-013, TC-014 | API | Missing/blank name, price and stock boundaries |
| REQ-007 Health check | TC-015, TC-028 | API / Performance | Health contract and approved load observation |
| REQ-008 Responsive layout | TC-016, TC-017, TC-027 | UI / Mobile | Mobile/desktop viewport and orientation |
| REQ-009 Keyboard accessibility | TC-018, TC-019 | Accessibility | Focus order, visibility and accessible name |
| DB-001 Database persistence | TC-022 | Database | Insert, read-back and cleanup |
| DB-002 Database constraints | TC-023, TC-024 | Database | Negative stock constraint and schema metadata |
| MOB-001 Android session | TC-025 | Mobile | Appium session and UI hierarchy smoke |
| MOB-002 Android app flow | TC-026 | Mobile | Planned application-specific flow; not implemented in starter |
| MOB-003 Mobile layout | TC-027 | Mobile | Orientation and viewport validation |
| PERF-001 Health workload | TC-028 | Performance | JMeter health sampler |
| PERF-002 Catalogue workload | TC-029 | Performance | JMeter product-list sampler |
| PERF-003 Load errors | TC-030 | Performance | Failed sample and response-code analysis |

## Evidence mapping
| Discipline | Evidence expected |
|---|---|
| Manual / UI | Execution log, screenshots, browser details |
| API | JUnit XML, sanitized request/response and endpoint results |
| Database | JDBC JUnit XML and sanitized SQL output |
| Mobile | Appium JUnit XML, device/OS details, screenshot and logs |
| Performance | JMeter JTL, HTML dashboard, workload and environment record |

Use the canonical EXECUTION_LOG_TEMPLATE.csv as the execution register. Keep test design in DETAILED_TEST_CASES.csv; do not overwrite expected results with actual results. Link Evidence IDs and defect IDs from the execution register.
