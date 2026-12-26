# Client Review Guide — Webin QA Demo

## What this repository demonstrates
This is a synthetic, self-contained QA engineering demonstration. It shows how a QA resource can structure test work across requirements analysis, test design, automation, execution evidence, defect communication and release recommendations.

It is not client work. No client names, production outcomes, SLA claims, benchmark results or unverified pass rates are represented.

## Suggested 15-minute walkthrough
1. **Context (2 min):** Open the sample storefront and explain the synthetic scope, assumptions and quality risks.
2. **Test strategy (2 min):** Review the test plan, scenario matrix and traceability assets in `manual-qa/`.
3. **Automation (4 min):** Show Playwright UI checks, Selenium Java checks and REST Assured API checks. Explain what each suite validates and what it does not.
4. **Data and performance (2 min):** Explain the separate PostgreSQL/JDBC lab and the JMeter workload plan. The sample API uses in-memory data; PostgreSQL is a separate test lab.
5. **Evidence and reporting (3 min):** Show JUnit XML, Playwright output, JMeter JTL and the report generator. Use only reports generated from actual execution artifacts.
6. **Decision (2 min):** Explain open risks, unresolved defects, coverage gaps and the release recommendation criteria.

## What a client should evaluate
- Can the QA engineer clarify requirements and identify ambiguity?
- Are test cases traceable to requirements and risks?
- Are automation checks stable, maintainable and useful?
- Are failures diagnosable from logs and evidence?
- Are environment, data and execution limitations disclosed?
- Does the report support a clear release decision?

## Evidence status
Before presenting a run as completed, execute it and retain:
- Commit SHA and run timestamp
- Environment, browser/device and application build
- Exact command and suite
- Raw JUnit XML / JMeter JTL / manual execution record
- Screenshots, logs and defect references where relevant
- Generated report and reviewer notes

A green CI run proves only the checks actually executed in that workflow. Appium/mobile and JMeter remain separate controlled runs unless their real artifacts are supplied. Untouched manual rows remain NOT_RUN.

## Known boundaries
- Synthetic demo app; not a production application.
- API product data is in memory; PostgreSQL lab is independent.
- Android Appium starter is a session smoke test, not full app coverage.
- iOS coverage is a manual checklist; no iOS automation is claimed.
- Performance results are not available until an authorized workload is executed.
- Security, accessibility, visual regression and cross-device breadth require explicit scope and further implementation.

## How to discuss an engagement
Start with the client's business objective, application architecture, release cadence, critical user journeys, environments, access constraints and definition of done. Then agree scope, assumptions, exclusions, test data, deliverables, communication cadence and acceptance criteria before estimating.
