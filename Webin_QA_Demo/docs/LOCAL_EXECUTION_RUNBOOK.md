# Local Execution Runbook — First Complete QA Demonstration

This runbook is designed for Windows PowerShell. Run from a fresh clone of the repository.

## 0. Prerequisites
- Git
- Node.js 20+ and npm
- Python 3.10+ (only for report generation)
- Java 17+ and Maven 3.9+ (for Java suites)
- Playwright browser installation (installed in the Playwright project)

Open PowerShell and clone the repository if it is not already present:

```powershell
git clone https://github.com/Webin-Technologies/Projects.git
cd Projects
```

## 1. Start the sample application
Terminal 1:

```powershell
cd Webin_QA_Demo/sample-app
npm install
npm start
```

Expected startup message: Webin QA demo listening on 3100.

Verify in Terminal 2:

```powershell
Invoke-RestMethod http://127.0.0.1:3100/health
Invoke-RestMethod http://127.0.0.1:3100/api/products
```

Expected: health status UP and three synthetic product records. Do not continue if the app is not healthy.

## 2. Execute manual test cases
Use:
- `manual-qa/DETAILED_TEST_CASES.csv` as the designed test case catalogue.
- `manual-qa/EXECUTION_LOG_TEMPLATE.csv` as the cycle execution log.
- `manual-qa/TEST_DATA_CATALOG.csv` for repeatable test data.

Execute TC-001 through TC-014. For each case:
1. Record build/commit, environment and browser/device.
2. Follow the exact steps and compare actual with expected.
3. Set PASS, FAIL, BLOCKED or NOT_RUN. Do not use PASS without executing.
4. Add executor and timestamp with timezone.
5. If failed, create a defect from `manual-qa/DEFECT_TEMPLATE.md` and link the Evidence ID.
6. Capture evidence using `manual-qa/EVIDENCE_CAPTURE_GUIDE.md`.

API examples:

```powershell
Invoke-RestMethod http://127.0.0.1:3100/api/products/101
try { Invoke-RestMethod http://127.0.0.1:3100/api/products/99999 } catch { $_.Exception.Response.StatusCode.value__ }
$body = @{ name = "QA Demo Mouse"; price = 799; stock = 5 } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:3100/api/products -ContentType "application/json" -Body $body
```

Note: products are held in memory. A server restart resets newly created products.

## 3. Run Playwright UI automation
Open a third terminal from repository root:

```powershell
cd Webin_QA_Demo/ui-automation/playwright
npm install
npx playwright install chromium
npm test
```

Artifacts:
- `playwright-report/index.html`
- `playwright-results.xml`
- failure traces under Playwright output folder

The Playwright config starts the sample app automatically when it is not already running. If port 3100 is occupied, stop the other process or set a different BASE_URL and configure the app port consistently.

## 4. API automation and other suites
Run API Java suite from `Webin_QA_Demo/api-testing` with `mvn test`. Follow the DB, Selenium, mobile and JMeter README files for their own prerequisites. Do not report those suites as executed unless the relevant environment and artifacts exist.

## 5. Generate reports
From repository root:

```powershell
python -m pip install -r Webin_QA_Demo/reports/requirements.txt
New-Item -ItemType Directory -Force test-results/ui | Out-Null
Copy-Item Webin_QA_Demo/ui-automation/playwright/playwright-results.xml test-results/ui/playwright-results.xml
python Webin_QA_Demo/reports/generate_reports.py --artifacts test-results --output Webin_QA_Demo/reports/generated --commit LOCAL --environment "Windows / Chromium"
```

Review the generated reports and compare their test counts with raw artifacts. Do not edit source results to make the summary look better.

## 6. Sign-off and handover
Complete:
- `docs/templates/QA_SIGNOFF_TEMPLATE.md` for manual QA.
- `docs/templates/QA_SIGNOFF_TEMPLATE.md` again for automation, clearly labelling the suite and run.
- `manual-qa/TRACEABILITY.md` with actual requirement/test/defect/evidence links.
- `reports/TEST_EXECUTION_REPORT.md` only from verified run outputs.

The release owner, not QA alone, makes the final Go/No-Go decision.

## 7. What to send back for review
Share:
1. Terminal output from the app health check.
2. Playwright test summary and generated HTML/JUnit artifacts.
3. Any failed test's sanitized screenshot/trace and defect record.
4. Generated Word/PDF/Excel reports.
5. Any setup errors with the full command and error text.

Never share secrets or real customer data.
