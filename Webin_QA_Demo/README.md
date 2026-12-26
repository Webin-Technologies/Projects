# Webin QA Demo

A self-contained synthetic QA portfolio project covering manual QA, mobile testing, UI automation, API testing and automation, database testing and automation, performance testing, reporting and CI.

> **Transparency:** This is a purpose-built demo using synthetic data and a local sample application. It is not client work. Test assets are supplied, but no execution result is claimed until runs are performed and artifacts reviewed. Do not publish fabricated pass rates, timings, throughput or client outcomes.

## Client-facing documentation
- [Client Review Guide](docs/CLIENT_REVIEW_GUIDE.md) — a structured 15-minute walkthrough and client evaluation checklist.
- [QA Delivery Playbook](docs/QA_DELIVERY_PLAYBOOK.md) — discovery through test design, execution, defect management and release recommendation.
- [Architecture and Coverage Map](docs/ARCHITECTURE_AND_COVERAGE.md) — system boundaries, tool responsibilities and limitations.
- [Engagement Deliverables](docs/ENGAGEMENT_DELIVERABLES.md) — before/during/after engagement checklist and status update format.
- [Practical Demo Walkthrough](docs/DEMO_WALKTHROUGH.md) — preparation, run sequence and evidence checklist.

## Coverage

| Discipline | Assets | Status |
|---|---|---|
| Manual QA | Test plan, scenario matrix, defect template, traceability | Test design supplied; execute manually |
| Mobile QA | Android/iOS checklist, device matrix, Appium Android starter | Checklist supplied; Appium requires device/emulator |
| UI automation | Playwright TypeScript, Selenium Java | Implemented; execution must be verified |
| API testing | Test strategy and Postman collection | Test design supplied |
| API automation | REST Assured Java/JUnit | Implemented; execution must be verified |
| Database testing | PostgreSQL schema, constraints and SQL checks | Test design supplied |
| Database automation | JDBC + JUnit checks | Implemented; PostgreSQL required |
| Performance | JMeter test plan and run guide | Plan supplied; controlled run pending |
| CI/CD | Project-level GitHub Actions workflow | Verify actual Actions run |
| Reporting | Evidence-based report generator | Generate from real output only |

## Structure
- sample-app — Node.js/Express synthetic storefront and REST API
- manual-qa — plan, scenarios, defect template and traceability
- mobile-testing — device checklist and Appium Android smoke starter
- ui-automation/playwright — browser automation
- ui-automation/selenium — Java Selenium automation
- api-testing — REST Assured and Postman collection
- database-testing — PostgreSQL schema, SQL checks and JDBC automation
- performance-testing/jmeter — JMeter workload
- .github/workflows — CI workflow
- reports — execution report generator and templates
- docs — client walkthrough, delivery process, architecture and deliverables

## Quick start
Requirements: Node.js 20+, Java 17+, Maven 3.9+, PostgreSQL 15+ (DB suite), JMeter 5.6+ (performance), Android emulator/device + Appium 2 (Android automation).

1. Start the app: `cd Webin_QA_Demo/sample-app && npm install && npm start`; open http://localhost:3100.
2. Playwright: `cd Webin_QA_Demo/ui-automation/playwright && npm install && npx playwright install chromium && npm test`.
3. Selenium: `cd Webin_QA_Demo/ui-automation/selenium && mvn test`.
4. API: `cd Webin_QA_Demo/api-testing && mvn test`.
5. Database: create PostgreSQL database `webin_demo`, apply `database-testing/sql/schema.sql`, set DB_URL/DB_USER/DB_PASSWORD, then run `cd Webin_QA_Demo/database-testing && mvn test`.
6. Mobile: follow `mobile-testing/README.md`; Appium Android smoke requires an emulator and Appium server. No iOS automation execution is included.
7. Performance: follow `performance-testing/jmeter/README.md`. Only load-test systems you own or are expressly authorized to test.

## Configuration
- BASE_URL defaults to http://127.0.0.1:3100.
- DB_URL defaults to jdbc:postgresql://localhost:5432/webin_demo; DB_USER and DB_PASSWORD configure credentials.
- APPIUM_URL defaults to http://127.0.0.1:4723; ANDROID_APP_PATH is optional.
- JMeter host, port, threads, rampup and duration are configurable.

## Automated multi-format reporting
See [Reporting Guide](reports/README.md). The report generator is designed to produce individual Word, PDF and Excel reports for suites plus consolidated reports. Excel includes summary, test-level details, performance metrics and charts. Manual/mobile outcomes must be entered from real execution evidence using `reports/manual-execution-template.csv`. JMeter metrics are included only when a real JTL file is supplied. Missing test artifacts are labelled NOT RUN, never PASS.

## Evidence and limitations
Attach console output, JUnit XML, Playwright HTML report, JMeter JTL/HTML dashboard, database logs and device details. Update `reports/TEST_EXECUTION_REPORT.md` only from actual results. A green workflow proves only the suites executed by that workflow. The mobile project has no real APK/IPA; the Android example is an Appium session smoke test and iOS is manual checklist only. The sample API uses in-memory product data; the PostgreSQL suite is a separate database-testing lab and is not the API persistence layer. Performance tests are deliberately not run automatically in shared CI.

The sample application is not production software. Add an explicit license before third-party reuse.
