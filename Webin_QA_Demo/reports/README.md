# Automated QA Reporting

The report generator creates **per-suite** and **consolidated** Word (.docx), PDF and Excel (.xlsx) reports. Excel includes Summary, Test Details and Performance sheets plus a suite comparison chart. Reports are based on actual imported test artifacts; absent suites are labelled NOT RUN.

## Supported inputs

- JUnit XML: Maven Surefire (Selenium, REST Assured, JDBC, Appium) and any compatible JUnit XML producer.
- Playwright: the project config emits JUnit XML (playwright-results.xml), which the report generator imports.
- JMeter: CSV JTL with column headers (include label, success, elapsed, Latency, timeStamp, responseCode).
- Manual/mobile execution: copy manual-execution-template.csv to test-results/manual-execution.csv and fill actual status, result, defect, executor, timestamp and evidence.

## Run locally

From the project root:

```bash
python -m pip install -r reports/requirements.txt
python reports/generate_reports.py --artifacts test-results --output reports/generated --commit LOCAL --environment "Windows 11 / Chrome"
```

Place test artifacts under test-results/ first. Example:
- test-results/api/TEST-com.webin.demo.ProductsApiTest.xml
- test-results/selenium/TEST-com.webin.demo.StoreTest.xml
- test-results/database/TEST-com.webin.demo.DatabaseIntegrityTest.xml
- test-results/mobile/TEST-com.webin.demo.AndroidSessionSmokeTest.xml
- test-results/performance/run.jtl
- test-results/manual-execution.csv

## Report contents

Each suite gets its own Word (.docx), PDF and Excel (.xlsx) report, plus a consolidated set in all three formats. Word/PDF embed execution charts and, when JTL exists, a response-time chart. Excel includes Summary, Test Details and Performance sheets with suite comparison and latency charts. Reports include run metadata, total/executed/passed/failed/skipped/blocked/not-run counts, pass rate only when tests actually executed, test-by-test status and duration, details/evidence, and JMeter throughput, error rate, average/median/p90/p95/p99/min/max latency where JTL samples exist.

## Important interpretation

- A missing artifact means NOT RUN, not PASS.
- Manual tests must be entered with real execution status; untouched template rows stay NOT_RUN.
- JMeter metrics are computed from the imported JTL only. They are not an SLA or production capacity claim.
- CPU/memory, device model, OS/browser versions and tester identity are not guessed; add them as run metadata/evidence.
- Reports are generated from test results; they do not make tests pass or execute tests themselves.
