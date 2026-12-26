# Generate Client-Ready QA Reports

The Python report generator creates individual suite reports and a consolidated report in Word (.docx), PDF and Excel (.xlsx), plus a JSON summary. It reads raw test artifacts; it does not execute tests or infer missing results.

## Supported inputs

| Input | Location / format | Notes |
|---|---|---|
| JUnit XML | Any nested `*.xml` under the artifact folder | Playwright JUnit XML and Maven Surefire XML |
| Manual execution | `manual-execution.csv` at the artifact folder root | Copy the completed [execution log](../manual-qa/EXECUTION_LOG_TEMPLATE.csv); keep the expected column names |
| JMeter | Any nested `*.jtl` CSV file | Include headers such as label, success, elapsed, Latency, timeStamp and responseCode |

Manual status values accepted: PASS / PASSED, FAIL / FAILED, BLOCKED, SKIPPED and NOT_RUN. The generator normalizes PASS/FAIL. Pass rate is passed divided by passed plus failed; skipped, blocked and not-run are excluded and shown separately.

## Run locally

From the repository root:

```powershell
python -m pip install -r Webin_QA_Demo/reports/requirements.txt
New-Item -ItemType Directory -Force test-results | Out-Null
Copy-Item Webin_QA_Demo/manual-qa/EXECUTION_LOG_TEMPLATE.csv test-results/manual-execution.csv
New-Item -ItemType Directory -Force test-results/ui | Out-Null
Copy-Item Webin_QA_Demo/ui-automation/playwright/playwright-results.xml test-results/ui/playwright-results.xml
python Webin_QA_Demo/reports/generate_reports.py --artifacts test-results --output Webin_QA_Demo/reports/generated --commit LOCAL --environment "Windows / Chromium"
```

Only copy the Playwright XML after the suite has actually run. Fill the copied manual execution CSV from actual results before generating a client report.

## Outputs

- Per-suite Word, PDF and Excel reports
- Consolidated Word, PDF and Excel reports
- `summary.json`
- Execution summary chart and performance latency chart when source data exists

Excel contains Summary, Test Details and Performance sheets. Performance metrics are populated only when JMeter JTL data is supplied.

## Interpretation and controls

- Missing suite artifact means NOT RUN, not PASS.
- Untouched manual rows remain NOT_RUN.
- Pass rate excludes skipped, blocked and not-run cases.
- JMeter metrics describe only the supplied JTL and its recorded workload; they are not an SLA or production capacity claim.
- Device model, OS/browser versions, tester identity and resource telemetry are not guessed.
- Preserve raw artifacts and compare generated counts with source results before delivery.
- Do not publish generated files until reviewed for sensitive data and accuracy.
