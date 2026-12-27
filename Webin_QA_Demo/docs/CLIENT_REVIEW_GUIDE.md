# Client Review Guide — Webin QA Demo

## Purpose
Use this guide to review how Webin Technologies approaches quality delivery. The repository is a synthetic portfolio demonstration, not client work. It contains no client outcomes, production benchmarks or unverified pass-rate claims.

## Suggested 15-minute walkthrough

| Time | Show | Explain |
|---|---|---|
| 2 min | [Lifecycle and operating model](QA_LIFECYCLE_AND_OPERATING_MODEL.md) | Discovery, requirements, strategy, execution, defect lifecycle, sign-off and continuous regression |
| 2 min | [Demo requirements](../manual-qa/DEMO_REQUIREMENTS.md), [test cases](../manual-qa/DETAILED_TEST_CASES.csv) and [traceability](../manual-qa/TRACEABILITY.md) | How business requirements become testable and traceable coverage |
| 4 min | Playwright, Selenium and REST Assured projects | What is automated, why these cases are selected and how failures are diagnosed |
| 2 min | PostgreSQL lab and JMeter plan | DB testing is a separate lab; performance requires an authorized controlled run |
| 3 min | [Report reference](QA_REPORT_REFERENCE.md) and generated artifacts | What the client receives and how results link to raw evidence |
| 2 min | [QA sign-off](templates/QA_SIGNOFF_TEMPLATE.md) | How residual risks are communicated and who makes the release decision |

## What the client should be able to verify
- Requirements, acceptance criteria, scenarios and test cases are connected by stable IDs.
- Execution status is evidence-based and includes blocked/not-run cases.
- Defects contain reproducible steps, expected/actual results, impact and proof.
- Fixes are retested on a named build and linked to regression evidence.
- Automation has diagnostics and maintainable code, not just scripts.
- Reports identify scope, environment, build, run window, source artifacts and limitations.
- QA recommendation is distinct from the client's final Go/No-Go decision.

## Evidence to retain before calling a run complete
- Commit SHA and run timestamp
- Environment, browser/device and application build
- Exact command and suite
- Raw JUnit XML, Playwright HTML/JUnit output, JMeter JTL or completed manual execution log
- Screenshots, logs, traces and defect references where relevant
- Generated report and reviewer notes

A green CI run proves only the checks executed in that workflow. The current workflow runs a conservative JMeter smoke workload against its own local demo app; it is not a benchmark or capacity claim. Appium/mobile remains a separate controlled run. Untouched manual rows remain NOT_RUN.

## Known boundaries
- Synthetic demo app; not production software.
- API product data is in memory; PostgreSQL lab is independent.
- Android Appium starter is a session smoke test, not full app-specific coverage.
- iOS coverage is a manual checklist; no iOS automation is claimed.
- CI publishes a low-volume JMeter integration smoke result; any benchmark or capacity conclusion requires a separately agreed workload and environment.
- Security, accessibility, visual regression and broad cross-device coverage require explicit scope and implementation.

## Engagement discovery
For a real engagement, start with business objectives, application architecture, release cadence, critical user journeys, environments, access constraints and definition of done. Agree scope, assumptions, exclusions, test data, deliverables, communication cadence and acceptance criteria before estimating.
