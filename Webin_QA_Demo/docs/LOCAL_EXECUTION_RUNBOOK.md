# Run the Webin QA Demo Locally

This guide is the practical starting point for executing the sample project on Windows PowerShell. It separates manual execution from automated suites and report generation.

## 1. Prerequisites
- Git
- Node.js 20+ and npm
- Python 3.10+ for report generation
- Java 17+ and Maven 3.9+ for Java suites
- PostgreSQL 15+ for database automation
- JMeter 5.6+ for performance testing
- Android emulator/device and Appium 2 only for the optional Android session smoke

Clone and enter the repository:

```powershell
git clone https://github.com/Webin-Technologies/Projects.git
cd Projects
```

## 2. Start and verify the sample application
Terminal 1:

```powershell
cd Webin_QA_Demo/sample-app
npm install
npm start
```

Expected message: `Webin QA demo listening on 3100`.

Terminal 2, from the repository root:

```powershell
Invoke-RestMethod http://127.0.0.1:3100/health
Invoke-RestMethod http://127.0.0.1:3100/api/products
```

The health response should show UP and the catalogue should return three synthetic products. Stop and resolve setup errors before proceeding.

## 3. Manual QA execution
Open:
- [Demo requirements and acceptance criteria](../manual-qa/DEMO_REQUIREMENTS.md)
- [Detailed test cases TC-001 to TC-014](../manual-qa/DETAILED_TEST_CASES.csv)
- [Test data catalogue](../manual-qa/TEST_DATA_CATALOG.csv)
- [Execution log](../manual-qa/EXECUTION_LOG_TEMPLATE.csv)
- [Evidence and defect proof guide](../manual-qa/EVIDENCE_CAPTURE_GUIDE.md)

From the repository root, first create the artifact folder and copy the log: `New-Item -ItemType Directory -Force test-results | Out-Null` and `Copy-Item Webin_QA_Demo/manual-qa/EXECUTION_LOG_TEMPLATE.csv test-results/manual-execution.csv`. Then execute each case and record actual outcome, build, environment, browser/device, executor and timestamp with timezone in that copied file. Use PASS only when expected and actual results match. For a failure, create a defect with reproducible steps and evidence. Keep unexecuted cases NOT_RUN.

Example API checks, from PowerShell:

```powershell
Invoke-RestMethod http://127.0.0.1:3100/api/products/101
try { Invoke-RestMethod http://127.0.0.1:3100/api/products/99999 } catch { $_.Exception.Response.StatusCode.value__ }
$body = @{ name = "QA Demo Mouse"; price = 799; stock = 5 } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:3100/api/products -ContentType "application/json" -Body $body
```

The sample API stores products in memory. A server restart resets products created during a run.

## 4. Playwright UI automation
From repository root, open a new terminal:

```powershell
cd Webin_QA_Demo/ui-automation/playwright
npm install
npx playwright install chromium
npm test
```

Expected artifacts after a completed run:
- `playwright-report/index.html`
- `playwright-results.xml`
- failure traces in the Playwright output folder

The Playwright config starts the sample app if it is not already running. If port 3100 is occupied, stop the conflicting process first.

## 5. Other test disciplines
- **API automation:** from `Webin_QA_Demo/api-testing`, run `mvn test` while the sample app is running.
- **Selenium:** from `Webin_QA_Demo/ui-automation/selenium`, run `mvn test` while the sample app is running.
- **Database:** create PostgreSQL database `webin_demo`, apply `Webin_QA_Demo/database-testing/sql/schema.sql`, set DB_URL, DB_USER and DB_PASSWORD, then run `mvn test` from `Webin_QA_Demo/database-testing`. This database lab is independent of the API's in-memory data.
- **Mobile:** follow `Webin_QA_Demo/mobile-testing/README.md`. Android Appium is a session smoke test, not full application coverage. iOS is a manual checklist.
- **Performance:** follow `Webin_QA_Demo/performance-testing/jmeter/README.md`. Run only against a system you own or are explicitly authorized to test.

Do not report a suite as executed unless its environment was available and its output artifact exists.

## 6. Generate reports from real artifacts
From repository root, after a Playwright run:

```powershell
python -m pip install -r Webin_QA_Demo/reports/requirements.txt
New-Item -ItemType Directory -Force test-results/ui | Out-Null
Copy-Item Webin_QA_Demo/ui-automation/playwright/playwright-results.xml test-results/ui/playwright-results.xml
python Webin_QA_Demo/reports/generate_reports.py --artifacts test-results --output Webin_QA_Demo/reports/generated --commit LOCAL --environment "Windows / Chromium"
```

Review the generated Word, PDF and Excel files against the raw test artifacts. Missing artifacts must remain NOT_RUN; do not manually edit results to improve a summary.

## 7. Sign-off and handover
Use:
- [QA Sign-off Template](templates/QA_SIGNOFF_TEMPLATE.md)
- [Timeline and Quality Gates](templates/QA_TIMELINE_AND_GATES.md)
- [Requirements Traceability](../manual-qa/TRACEABILITY.md)
- [Execution Report Template](../reports/TEST_EXECUTION_REPORT.md)

Complete a separate sign-off record for manual and automation scope. QA makes an evidence-based recommendation; the authorized release owner makes the final Go/No-Go decision.

## 8. What to share for review
Share the health-check output, Playwright summary, generated reports and any failed-test evidence/defect record. Include the exact command and full error text if setup fails. Remove credentials, tokens and customer data before sharing.
