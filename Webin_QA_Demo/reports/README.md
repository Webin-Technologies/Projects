# Client-Ready QA Reporting

Generate individual discipline reports and a consolidated report from actual test artifacts. Outputs include Word, PDF and Excel plus JSON and charts. The generator does not execute tests or invent results.

## Supported evidence
- JUnit XML: Playwright, Selenium, REST Assured, JDBC/JUnit and Appium, placed in nested folders.
- Manual execution: `manual-execution.csv` at artifact root with columns `test_id,suite,status,actual_result,defect_id,environment,executed_by,executed_at,evidence,cycle_id,build,device_browser,notes`.
- JMeter JTL: CSV with headers `timeStamp,elapsed,label,responseCode,success,Latency,threadName`.

Statuses accepted: PASS/PASSED, FAIL/FAILED, ERROR, BLOCKED, SKIPPED, NOT_RUN. Pass rate = passed / (passed + failed + error); blocked, skipped and not-run are excluded. Completion = executed / planned. Missing artifacts remain NOT RUN.

## Generate reports (PowerShell)
From repository root:
```powershell
python -m pip install -r Webin_QA_Demo/reports/requirements.txt
New-Item -ItemType Directory -Force test-results | Out-Null
Copy-Item Webin_QA_Demo/manual-qa/EXECUTION_LOG_TEMPLATE.csv test-results/manual-execution.csv
python Webin_QA_Demo/reports/generate_reports.py --artifacts test-results --output Webin_QA_Demo/reports/generated --commit LOCAL --build DEMO --environment "Windows / Chromium"
```
Copy only real JUnit XML and JMeter JTL files after the relevant tests have run. Complete manual rows using observed results before generating client reports.

## Result correlation and duplicate prevention
The execution template is the canonical 30-case inventory. CI automation results are mapped back to their canonical test IDs (Playwright/Selenium, REST Assured and JDBC). Multiple framework runs for the same test ID update one test-case record rather than increasing the planned-test total. If any mapped execution attempt fails or errors, the canonical case is reported as failed/error. Unmapped automation tests remain separate execution records and should be reviewed before client sign-off.

## Deliverables
For each available discipline: Word, PDF and Excel. Consolidated Word/PDF/Excel, JSON summary, execution-by-discipline chart, and JMeter latency-percentile/response-code charts when JTL data exists. Excel contains Executive Summary, Test Case Details, JMeter Performance and JMeter Samples sheets.

## Discipline interpretation
- UI: browser/viewport context, suite results, failure diagnostics and trace/screenshot references from supplied result files.
- API: JUnit outcome and test-level evidence; endpoint response-code analytics require API result exports.
- Database: JDBC/JUnit results; SQL integrity details require sanitized query evidence.
- Mobile: Appium test outcomes; attach device/OS/app build and logs. Current Android starter is session smoke only, iOS is manual checklist.
- Performance: sample count, error rate, average/median/p90/p95/p99/min/max latency, throughput where timestamps permit, response-code distribution and charts.

## Delivery safeguards
- A missing artifact is NOT RUN, not PASS.
- JMeter results describe only the supplied JTL and workload, not production capacity or an SLA.
- Do not interpret a passing Android session smoke as full mobile application coverage.
- Keep secrets and personal data out of evidence.
- Review generated values against raw artifacts before sending to a client.
- The generator has not been validated against every possible vendor-specific JUnit/JTL format; check parsing for each project before delivery.
