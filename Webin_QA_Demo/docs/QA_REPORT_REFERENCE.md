# QA Report Reference — Client Deliverables

Every report should include project/release/build/commit, environment and tool versions, scope and exclusions, execution window/timezone, source artifact names, prepared/reviewed by and report version.

## Functional and manual QA
Executive summary; requirements and scenario coverage; planned/executed/pass/fail/blocked/skipped/not-run; detailed case IDs, preconditions, test data, steps, expected and actual results; severity/priority defect register; evidence links; risk and release recommendation.

## UI automation
Browser/version, viewport, build and run ID; test counts, duration and retries; test-level status; screenshots, Playwright trace, browser console/network diagnostics; flaky tests and failure classification.

## API testing
Endpoint/method and requirement mapping; status code, headers and schema assertions; positive/negative/boundary/validation scenarios; sanitized request/response; response-time observations; defect and retest evidence. HTTP code charts require structured API result data.

## Database testing
Engine/version/schema; table/constraint/relationship coverage; SQL/JDBC test ID and expected/actual values or row counts; transaction/rollback/cleanup; duration where captured; sanitized SQL evidence and data-integrity defect impact.

## Performance testing
Workload mix, virtual users, ramp-up, duration, pacing, environment and thresholds; total samples, throughput, error rate, response-code distribution, average/median/p90/p95/p99/min/max latency; resource telemetry if collected; bottleneck analysis and limits. Attach raw JTL and JMeter HTML dashboard. No production capacity conclusion without representative environment and agreed workload.

## Mobile testing
Device model, OS, app build, screen/orientation, network; install/launch/core flow/permission/interruption coverage; screenshots/video/logs/crash evidence; unsupported device combinations and exclusions. Current repository Android Appium starter validates session/UI hierarchy only; it is not end-to-end application automation. iOS is manual checklist only.

## Defect and sign-off
Each defect: unique ID, linked requirement/test, build/environment, reproducible steps, expected/actual, severity/priority, impact, evidence, owner, fix build and retest. QA recommendation must state unresolved risks; release owner makes Go/No-Go decision.

## Test identity and duplicate prevention
The 30-case execution inventory is the canonical test-case list. CI results from Playwright, Selenium, REST Assured and JDBC are correlated to matching test IDs so a case is counted once in the planned/executed summary. When multiple frameworks exercise the same case, their evidence is retained against that case; a failed/error attempt takes precedence over a pass.

## Generated outputs
The report generator creates individual and consolidated Word/PDF/Excel, JSON summary and charts from supplied evidence. Empty suite artifacts remain NOT RUN. Validate every report against raw artifacts before client delivery.
