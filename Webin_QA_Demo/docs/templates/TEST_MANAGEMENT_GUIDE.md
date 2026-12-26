# Test Management Standards

The working test-case catalogue for this demo is [DETAILED_TEST_CASES.csv](../../manual-qa/DETAILED_TEST_CASES.csv). Use it for test design. Use [EXECUTION_LOG_TEMPLATE.csv](../../manual-qa/EXECUTION_LOG_TEMPLATE.csv) for each execution cycle. Do not overwrite prior run evidence when a case is executed against a new build.

## Detailed test case standard
Every case should have:
- Unique Test Case ID and linked Requirement ID / User Story / Scenario ID.
- Module, feature, objective and concise title.
- Preconditions and controlled test data.
- Numbered, reproducible steps and observable expected result.
- Test type, risk-based priority and automation candidacy.
- Environment/build/browser/device metadata.
- Execution status, executor and timestamp.
- Linked Defect ID and Evidence ID where applicable.

Keep one independently executable objective per case. Avoid vague expected results such as “works fine”. Use measurable UI states, values, status codes or database assertions.

## Execution statuses
- NOT_RUN: not attempted.
- PASS: actual result meets expected result.
- FAIL: actual result does not meet expected result.
- BLOCKED: a dependency or environment prevents execution.
- SKIPPED: intentionally not executed with a documented reason.

Do not convert BLOCKED, SKIPPED or NOT_RUN to PASS. Separate product defects from automation, environment, infrastructure and test-data failures.

## Priority and severity
Test priority determines execution order based on business risk. Defect severity describes impact; defect priority describes urgency. Agree definitions with the client. Suggested severity:
- Critical: broad outage, data loss/corruption, major security exposure or core service unusable.
- High: major function unusable with no reasonable workaround.
- Medium: function impaired, limited impact or workaround exists.
- Low: minor/cosmetic issue with little business impact.

## Proof and evidence rules
Use the [Evidence Register](EVIDENCE_REGISTER.csv) and [Evidence Capture Guide](../../manual-qa/EVIDENCE_CAPTURE_GUIDE.md). Every evidence item should link to a test case and, where applicable, a defect and requirement. Capture timestamp/timezone, build, environment and browser/device. Redact credentials, tokens and personal data. Preserve original raw artifacts; do not edit evidence to make a result appear successful.

## Sign-off controls
Use the [QA Sign-off Template](QA_SIGNOFF_TEMPLATE.md) and [Timeline and Quality Gates](QA_TIMELINE_AND_GATES.md). QA sign-off is an evidence-based recommendation, not a guarantee that no defects exist. The named release authority owns the final Go/No-Go decision. Record explicit approval, accepted risks, approver and timestamp.
