# Evidence Capture and Defect Proof Guide

## Evidence naming convention
Use: `EV-<AREA>-<TESTCASE>-<SEQUENCE>_<BUILD>_<YYYYMMDD>.<ext>`

Examples:
- `EV-UI-TC-003-01_demo-build_20261227.png`
- `EV-API-TC-008-01_demo-build_20261227.txt`
- `EV-UI-TC-004-01_demo-build_20261227.webm`

These are naming examples only; create files only after a real run.

## What to capture
| Test type | Minimum evidence |
|---|---|
| UI / functional | Screenshot or video, URL, browser/version, build, timestamp |
| API | Sanitized request, response status/body/headers, client/tool version |
| DB | Sanitized SQL, expected/actual rows, DB/version, transaction outcome |
| Performance | JMeter JTL, HTML dashboard, workload parameters, environment/resource notes |
| Mobile | Device model, OS, app/browser version, screen recording, screenshot, logs |
| Automation | Run ID, commit/build, JUnit XML, HTML report, trace/screenshot, console logs |

## Defect proof checklist
1. Reproduce on a known build and environment.
2. Record preconditions and sanitized test data.
3. Capture exact steps, expected result and actual result.
4. Capture evidence showing the mismatch; include URL/request/SQL context where relevant.
5. Record frequency/reproducibility and business impact.
6. Link requirement, scenario, test case, execution and evidence IDs.
7. Assign severity and priority separately.
8. When a fix is supplied, retest on the stated fixed build.
9. Close only after retest evidence confirms the expected result; otherwise reopen with new proof.

## Privacy and security
Never commit passwords, API tokens, session cookies, customer data or production secrets. Redact personal/sensitive fields. Use client-approved evidence storage and retention rules. The repository is a portfolio demo; do not put client evidence here without written authorization.

## Sample defect (training simulation only)
- ID: DEMO-DEF-001
- Linked test: TC-004
- Title: Add-to-cart confirmation does not identify selected product
- Expected: Confirmation identifies product ID selected
- Simulated actual: Generic confirmation text is displayed
- Severity/Priority: Medium / Medium
- Status: TRAINING EXAMPLE — NOT AN OBSERVED DEFECT
- Evidence: No evidence attached; do not mark as a real defect.

Replace the simulated actual and status only when you observe a real failure and capture proof.
