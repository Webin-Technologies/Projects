# Webin QA Demo

A synthetic, runnable portfolio project demonstrating how Webin Technologies approaches end-to-end software quality: requirement analysis, test design, manual execution, defect management, automation, reporting, sign-off and ongoing regression.

> **Transparency:** This is a purpose-built portfolio demonstration using synthetic data. It is not client work. Test assets and automation are provided, but no execution result is claimed until a real run and its artifacts have been reviewed.

## Start here — client journey

| Step | What to review | Client question it answers |
|---:|---|---|
| 1 | [End-to-End QA Lifecycle](docs/QA_LIFECYCLE_AND_OPERATING_MODEL.md) | How will Webin manage quality from discovery through regression? |
| 2 | [Requirements and Acceptance Criteria](manual-qa/DEMO_REQUIREMENTS.md) | How do we turn business needs into testable scope? |
| 3 | [Detailed Test Case Sheet](manual-qa/DETAILED_TEST_CASES.csv) and [Traceability Matrix](manual-qa/TRACEABILITY.md) | How do we prove coverage and trace failures to requirements? |
| 4 | [Execution and Evidence Guide](manual-qa/EVIDENCE_CAPTURE_GUIDE.md) | How do we execute, report defects and preserve proof? |
| 5 | [Report Reference](docs/QA_REPORT_REFERENCE.md) · [View detailed execution reports](https://github.com/Webin-Technologies/Projects/actions/workflows/webin-qa-demo.yml) | What do the reports contain, and where can the client review generated results? |
|   | [Download execution reports (PDF, Word and Excel)](https://github.com/Webin-Technologies/Projects/actions/workflows/webin-qa-demo.yml) | Download the consolidated report artifact from the latest successful run. |
| 6 | [Sign-off and Quality Gates](docs/templates/QA_SIGNOFF_TEMPLATE.md) | How do we assess release readiness and record decisions? |
| 7 | [Local Execution Runbook](docs/LOCAL_EXECUTION_RUNBOOK.md) | How can the client reproduce and inspect the demonstration? |

For a short review meeting, use the [Client Review Guide](docs/CLIENT_REVIEW_GUIDE.md). For technical setup and commands, use the [Local Execution Runbook](docs/LOCAL_EXECUTION_RUNBOOK.md). For engagement planning and governance, review the [Engagement Deliverables](docs/ENGAGEMENT_DELIVERABLES.md), [Timeline and Quality Gates](docs/templates/QA_TIMELINE_AND_GATES.md), [Test Management Standards](docs/templates/TEST_MANAGEMENT_GUIDE.md) and [Evidence Register](docs/templates/EVIDENCE_REGISTER.csv).

## What is included

| Capability | Implementation / asset | Honest status boundary |
|---|---|---|
| Requirements and manual QA | Requirement baseline, scenarios, 30 detailed cases, test data, execution log, defect/evidence standards and traceability | Designed; local execution evidence is pending |
| Web UI automation | Playwright TypeScript and Selenium Java | Implemented; verify local and CI runs |
| API testing | Postman collection and REST Assured/JUnit | Implemented; uses sample API's in-memory data |
| Database testing | PostgreSQL schema, SQL checks and JDBC/JUnit | Separate database lab; PostgreSQL required |
| Mobile QA | Device checklist and Android Appium session smoke starter | Not full app-specific mobile coverage; iOS manual checklist only |
| Performance | JMeter plan for the local demo API | Controlled execution required; no benchmark claim |
| Reporting | Python generator for Word, PDF and Excel reports from raw artifacts | Validate generated reports against actual inputs |
| CI | GitHub Actions workflow | Check the actual [Actions runs](https://github.com/Webin-Technologies/Projects/actions) |

## Repository map

- `sample-app/` — synthetic Node.js/Express storefront and API
- `manual-qa/` — requirements, scenarios, detailed cases, data, execution log, evidence and traceability
- `ui-automation/playwright/` — Playwright TypeScript tests
- `ui-automation/selenium/` — Selenium Java tests
- `api-testing/` — REST Assured and Postman
- `database-testing/` — PostgreSQL schema, SQL and JDBC tests
- `mobile-testing/` — mobile checklist and Android Appium session smoke
- `performance-testing/jmeter/` — JMeter plan and run instructions
- `reports/` — artifact-based report generator and execution report template
- `docs/` — lifecycle, architecture, report reference, sign-off and runbook

## Run the first demonstration

1. Install Node.js 20+ and npm.
2. From `sample-app/`, run `npm install` and `npm start`.
3. Verify `http://127.0.0.1:3100/health`.
4. Execute the manual test cases and record actual results.
5. Run Playwright and inspect the HTML/JUnit outputs.
6. Run other suites only after their prerequisites are configured.
7. Generate reports from actual artifacts and review the source data.

Follow the [Local Execution Runbook](docs/LOCAL_EXECUTION_RUNBOOK.md) for exact PowerShell commands, setup, evidence and reporting instructions.

## Key delivery standards

- Requirement → story/acceptance criteria → scenario → test case → execution → defect → retest → regression → report → sign-off → automation mapping.
- Every result is tied to a build, environment and execution record.
- Missing evidence means NOT_RUN or BLOCKED, never PASS.
- Defects include reproducible steps, expected/actual results, impact and evidence.
- Automation is selected based on risk, repeatability, stability and maintenance cost—not simply to maximize script count.
- QA provides an evidence-based recommendation; the authorized release owner makes the final Go/No-Go decision.
- Sample API product data is in memory. PostgreSQL is a separate test lab, not the API persistence layer.
- Performance tests run only against owned or explicitly authorized targets.
- Android Appium is a session smoke starter; iOS automation is not included.

## Client engagement

Actual scope, deliverables, environments, timeline, service levels, tools, ownership and acceptance criteria are agreed during discovery and recorded in the engagement plan. This repository demonstrates the approach; it does not promise that every capability is included in every engagement.
