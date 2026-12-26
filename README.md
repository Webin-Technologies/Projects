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

## Structure

```text
Projects/
├── sample-app/                         # Synthetic Node.js demo storefront + API
├── ui-automation/
│   ├── playwright/                     # TypeScript browser tests
│   └── selenium/                       # Java Selenium tests
├── api-testing/                        # REST Assured tests
├── performance/jmeter/                 # JMeter test plan and instructions
└── .github/workflows/qa-demo.yml       # CI workflow
```

## Run locally

Prerequisites: Node.js 20+, Java 17+, Maven 3.9+ and Apache JMeter 5.6+ (for performance testing).

### Start the sample app

```bash
cd sample-app
npm start
```

Open http://localhost:3000. Health endpoint: http://localhost:3000/health.

### Playwright

```bash
cd ui-automation/playwright
npm install
npx playwright install chromium
npm test
```

### Selenium

Keep the sample app running, then:

```bash
cd ui-automation/selenium
mvn test
```

Selenium Manager resolves the browser driver. A compatible Chrome/Chromium browser is required.

### API tests

Keep the sample app running, then:

```bash
cd api-testing
mvn test
```

### JMeter

See [performance/jmeter/README.md](performance/jmeter/README.md). Start with its low-volume localhost smoke profile. Only test systems you own or have explicit written authorization to test. A localhost run is a functional demonstration, not a capacity benchmark.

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
