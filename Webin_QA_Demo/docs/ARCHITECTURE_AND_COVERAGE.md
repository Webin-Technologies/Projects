# Architecture and Coverage Map

## System boundary
The repository contains a synthetic Node.js/Express storefront and REST API plus independent test labs. It is a portfolio demonstration, not a production reference architecture.

```text
Browser
  |-- Playwright (TypeScript)
  |-- Selenium (Java)
  v
Sample Node.js / Express app :3100
  |
  +-- REST endpoints <--- REST Assured / Postman
  |
  +-- In-memory sample product data

Independent PostgreSQL test lab
  |-- schema.sql and SQL checks
  |-- JDBC + JUnit automation

Separate test workloads
  |-- Appium Android session smoke starter
  |-- JMeter performance plan (controlled run)

Evidence
  |-- JUnit XML / Playwright JUnit XML
  |-- JMeter CSV JTL
  |-- Manual execution CSV
  v
Python report generator
  |-- Word / PDF / Excel reports
  |-- Summary JSON
  v
GitHub Actions artifacts
```

## Coverage map

| Area | Tool / asset | What it demonstrates | Boundary |
|---|---|---|---|
| Manual QA | Plan, scenarios, defect template, traceability | Test design and documentation | Execution must be recorded |
| Web UI | Playwright TypeScript | Browser automation | Run against the local demo app |
| Web UI | Selenium Java | Java UI automation | Run against the local demo app |
| API | REST Assured, Postman | API test design and automation | API data is in-memory |
| Database | PostgreSQL, SQL, JDBC/JUnit | Schema and data-integrity checks | Separate lab; not API persistence |
| Android | Appium starter | Session/device connectivity smoke | Not full app-specific coverage |
| iOS | Manual checklist | Manual device test planning | No iOS automation |
| Performance | JMeter plan | Workload design and metric collection | Execute only with authorization |
| CI | GitHub Actions | Playwright, REST Assured, Selenium, PostgreSQL/JDBC and a conservative JMeter smoke workload | JMeter is a 2-VU local-demo integration smoke test, not a benchmark; mobile is not run in CI |
| Reporting | Python generator | Artifact-based reporting | Quality depends on supplied artifacts |

## CI scope
The workflow runs Playwright, REST Assured, Selenium and the PostgreSQL/JDBC suite in separate jobs, then combines downloaded artifacts, including JMeter JTL samples, into a consolidated report. Inspect the latest GitHub Actions run before claiming the pipeline is green. A workflow configuration alone is not execution evidence.

## Extension points
- Add contract/schema validation for APIs.
- Add accessibility checks and visual regression with agreed baselines.
- Add Docker Compose for reproducible local app/database setup.
- Add Allure or an HTML report only if it adds useful diagnostics beyond existing raw artifacts.
- Add Jira/Azure DevOps integration only after agreeing issue fields, permissions and workflow.
- Add browser/device matrix based on actual client usage analytics and supported platforms.
- Add security testing only within an approved scope and authorized environment.
