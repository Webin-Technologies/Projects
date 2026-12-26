# Requirements Traceability Matrix

> Test assets are designed; execution evidence must be added after a local run. Coverage does not mean passed.

| Requirement | User story | Acceptance criteria / scenario | Detailed test cases | Automation mapping | Evidence |
|---|---|---|---|---|---|
| REQ-001 Landing page | US-001 | TS-001 | TC-001 | Playwright store landing page | Capture screenshot after execution |
| REQ-002 Catalogue | US-001 | TS-002, TS-013 | TC-002, TC-003, TC-014 | Playwright catalogue; REST Assured product API | JUnit / Playwright report |
| REQ-003 Product lookup | US-001 | TS-004, TS-005 | TC-005, TC-006 | REST Assured API tests | Request/response evidence |
| REQ-004 Add-to-cart confirmation | US-002 | TS-003 | TC-004 | Playwright add-to-cart test | Screenshot / trace |
| REQ-005 Product creation | US-003 | TS-006 | TC-007 | REST Assured API tests | Sanitized request/response |
| REQ-006 Input validation | US-003 | TS-007, TS-008, TS-009 | TC-008, TC-009, TC-010 | REST Assured API tests | Sanitized request/response |
| REQ-007 Health check | US-001 | TS-010 | TC-011 | API suite / health probe | Health response |
| REQ-008 Responsive layout | US-004 | TS-011 | TC-012 | Playwright viewport test | Screenshot / test output |
| REQ-009 Keyboard accessibility | US-004 | TS-012 | TC-013 | Manual validation | Keyboard/focus evidence |

## Additional discipline coverage
| Discipline | Existing assets | Execution prerequisite | Report evidence |
|---|---|---|---|
| Database | PostgreSQL schema, SQL checks, JDBC/JUnit | Local PostgreSQL configured | JUnit XML and SQL output |
| Mobile | Android Appium session smoke starter; iOS manual checklist | Android emulator/device and Appium; iOS device/browser for manual checks | Device/OS, screenshot, logs |
| Performance | JMeter plan | Authorized dedicated test target and workload agreement | JTL and HTML dashboard |

Update the Evidence column with actual Evidence IDs and artifact paths after execution. Do not mark coverage as passed based only on code or test design.
