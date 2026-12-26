# Webin Technologies — QA Engineering Demo Suite

A public, reproducible demonstration of end-to-end quality engineering across UI automation, API testing and performance testing.

> **Demo disclosure:** This repository contains synthetic sample application code, test data and example scenarios. It is not a client project, does not represent a production system and does not claim real client outcomes or benchmark results.

## Coverage

| Area | Technology | Demonstration |
|---|---|---|
| UI automation | Playwright + TypeScript | Browser flows, assertions, screenshots and traces |
| UI automation | Selenium + Java | Browser automation with JUnit |
| API testing | REST Assured + Java | Positive and negative REST API checks |
| Performance testing | Apache JMeter | Parameterized load plan and response checks |
| CI | GitHub Actions | Automated Playwright and Java test execution |

## Featured project: Webin QA Demo

A comprehensive, self-contained QA portfolio project covering manual QA, mobile testing, UI automation, API testing and automation, database testing and automation, performance testing, reporting and CI. See [Webin_QA_Demo](Webin_QA_Demo/README.md) for the project guide, prerequisites and honest execution status.

## Featured project: Webin QA Demo

A comprehensive, self-contained QA portfolio project covering manual QA, mobile testing, UI automation, API testing and automation, database testing and automation, performance testing, reporting and CI. See [Webin_QA_Demo](Webin_QA_Demo/README.md) for the project guide, prerequisites and honest execution status.

## Structure

```text
Projects/
├── Webin_QA_Demo/                      # Comprehensive multi-discipline QA demo project
├── sample-app/                         # Original synthetic Node.js demo storefront + API
├── ui-automation/
│   ├── playwright/                     # TypeScript browser tests
│   └── selenium/                       # Java Selenium tests
├── api-testing/                        # REST Assured tests
├── performance/jmeter/                 # JMeter test plan and instructions
├── docs/LOCAL_EXECUTION_GUIDE.md       # Step-by-step VS Code guide
├── reports/DEMO_TEST_REPORT.md         # Transparent execution report
└── .github/workflows/qa-demo.yml       # CI workflow
```

## Run locally

For complete Windows/macOS/Linux setup and execution instructions, see [VS Code Local Execution Guide](docs/LOCAL_EXECUTION_GUIDE.md).

Quick start:

```bash
cd sample-app
npm start
```

Open http://localhost:3000. Then run the Playwright, Selenium and API suites using the commands in the execution guide. The JMeter plan and safe run instructions are in [performance/jmeter/README.md](performance/jmeter/README.md).

## Test report

See [Demo Test Report](reports/DEMO_TEST_REPORT.md) for implemented coverage, execution status, and the evidence/metrics to capture. Actual pass rates and performance metrics are intentionally left pending until measured in a real run.

## CI

GitHub Actions runs Playwright, API and Selenium tests on pushes and pull requests. JMeter load execution is intentionally excluded from CI because load tests require a controlled, authorized target and an agreed workload profile.

## Practices demonstrated

- Automated UI flows and clear assertions
- API status-code and response validation
- Configurable load-test parameters
- Test reports and failure artifacts
- CI integration
- No credentials, customer data or external target hosts

## About Webin Technologies

Webin Technologies provides software quality engineering services including functional testing, Selenium and Playwright automation, API testing, performance testing, database testing and QA consulting.

Website: https://www.webintechnologies.com
