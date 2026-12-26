# Webin Technologies | End-to-End QA Engineering

Webin Technologies demonstrates a structured QA delivery approach covering discovery, test strategy, manual and automated testing, defect management, evidence-based reporting, release recommendation and continuous regression.

> **Portfolio demonstration:** The repository uses synthetic data and a local demo application. It is not client work. Only verified execution artifacts should be presented as test results.

## Explore the client journey

1. **[QA lifecycle and operating model](Webin_QA_Demo/docs/QA_LIFECYCLE_AND_OPERATING_MODEL.md)** — how work is managed from requirement discovery to automation maintenance and regression.
2. **[Demo requirements](Webin_QA_Demo/manual-qa/DEMO_REQUIREMENTS.md)** — sample business requirements and acceptance criteria.
3. **[Detailed test cases](Webin_QA_Demo/manual-qa/DETAILED_TEST_CASES.csv)** and **[traceability](Webin_QA_Demo/manual-qa/TRACEABILITY.md)** — how requirements connect to execution and automation.
4. **[Evidence and defect process](Webin_QA_Demo/manual-qa/EVIDENCE_CAPTURE_GUIDE.md)** — reproducible proof, defect reporting and retesting.
5. **[QA Report Reference](Webin_QA_Demo/docs/QA_REPORT_REFERENCE.md)** · **[View Detailed Execution Reports](https://webin-technologies.github.io/Projects/)** — open the report contents and required sections for functional, UI, API, database, performance, mobile and sign-off.

   **[Download execution reports (PDF, Word and Excel)](https://github.com/Webin-Technologies/Projects/actions/workflows/webin-qa-demo.yml)** — open the latest successful run and download its consolidated report artifact.
6. **[QA sign-off](Webin_QA_Demo/docs/templates/QA_SIGNOFF_TEMPLATE.md)** — release recommendation, residual risk and approval.
7. **[Local execution runbook](Webin_QA_Demo/docs/LOCAL_EXECUTION_RUNBOOK.md)** — run the sample project and generate reports.

## Execution reports and downloads

Reports are generated from the latest CI execution artifacts, not from placeholder metrics. Open the [Webin QA Demo workflow runs](https://github.com/Webin-Technologies/Projects/actions/workflows/webin-qa-demo.yml), select the latest **successful** run, and download the **webin-qa-demo-consolidated-reports** artifact from its Artifacts section. The ZIP contains the consolidated and discipline-specific reports in **PDF, Word (.docx) and Excel (.xlsx)** formats, plus the source execution evidence. Download the ZIP and open the format you need. Failed runs may still publish diagnostic artifacts; do not treat those as approved results.

The [detailed test case sheet](https://github.com/Webin-Technologies/Projects/blob/main/Webin_QA_Demo/manual-qa/DETAILED_TEST_CASES.csv) opens as a GitHub file preview. The [QA report reference](https://github.com/Webin-Technologies/Projects/blob/main/Webin_QA_Demo/docs/QA_REPORT_REFERENCE.md) explains the contents of each discipline report.

## Technical capabilities demonstrated

| Area | Tools / approach |
|---|---|
| Web UI automation | Playwright, Selenium |
| API testing | REST Assured, Postman |
| Database testing | PostgreSQL, SQL, JDBC |
| Mobile | Appium Android session smoke; manual device checks |
| Performance | Apache JMeter |
| Reporting | Python, Word, PDF, Excel |
| CI | GitHub Actions |
| Manual QA | Requirements, test design, execution, defects, traceability and sign-off |

## Project

Open the [Webin QA Demo](Webin_QA_Demo/README.md) for scope, architecture boundaries, prerequisites and execution instructions.

See the [GitHub Actions runs](https://github.com/Webin-Technologies/Projects/actions) for actual pipeline status. A workflow definition alone is not proof of a successful run.

Website: https://www.webintechnologies.com
