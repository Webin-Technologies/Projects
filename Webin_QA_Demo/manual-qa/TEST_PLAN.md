# Manual and Cross-Discipline QA Test Plan

## Objective
Validate the Webin demo storefront and its supporting API, PostgreSQL lab, Android automation starter and JMeter workload. This plan separates test design from actual execution evidence.

## Scope and designed coverage
The detailed case inventory contains 30 cases:
- Storefront and functional UI: TC-001, TC-003 to TC-005, TC-016 to TC-017
- API and validation: TC-002, TC-007 to TC-015, TC-020 to TC-021
- Accessibility: TC-006, TC-018 to TC-019
- Database: TC-022 to TC-024
- Android/mobile: TC-025 to TC-027
- Performance: TC-028 to TC-030

The inventory is a design baseline, not proof that any case has executed or passed.

## Entry criteria
- Sample app starts and GET /health returns HTTP 200 with status UP.
- PostgreSQL schema is deployed before database cases.
- Android device/emulator and Appium server are available before Appium cases.
- Performance target is owned or explicitly authorized and workload/thresholds are agreed before JMeter execution.
- Test data, environment and build are recorded.

## Exit criteria
- In-scope critical cases have an execution status and evidence.
- Failed cases have reproducible defect records.
- Blocked, skipped and not-run cases are explained.
- Coverage and outstanding risks are reviewed.
- QA recommendation is recorded separately from release-owner Go/No-Go.

## Environment and evidence
Record OS, browser/device and versions, app build/commit, Node/Java versions, database version, JMeter version, workload parameters, tester and execution timestamp. Retain sanitized request/response evidence, screenshots, traces, logs, SQL output and JMeter JTL/dashboard as applicable.

## Known boundaries
The API sample app uses in-memory data; PostgreSQL lab is separate. Android Appium starter is session/UI-hierarchy smoke only. iOS is manual checklist only. JMeter plan is a demo workload and cannot substantiate production capacity.
