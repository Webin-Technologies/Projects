# Test Management Standards

## Detailed test case format
The CSV template in this folder is the canonical detailed case structure. Every test case should have:
- Unique Test Case ID and linked Requirement ID
- Module, feature, scenario and concise title
- Objective, preconditions and controlled test data
- Numbered reproducible steps and an observable expected result
- Test type and risk-based priority
- Automation candidacy and implementation status
- Environment/build/browser/device metadata
- Execution status, executor, timestamp
- Linked Defect ID and Evidence ID where applicable

Keep one independently executable test objective per case. Avoid vague expected results such as “works fine”. Use measurable outcomes, field values, status codes, UI state or database assertions. Separate test design from execution history if the same case is run across multiple builds; retain a run ID and append a new execution record rather than overwriting prior evidence.

## Status vocabulary
- NOT_RUN: not attempted.
- PASSED: actual result meets expected result.
- FAILED: actual result does not meet expected result.
- BLOCKED: cannot execute because a dependency or environment prevents it.
- SKIPPED: intentionally not executed with a documented reason.

Do not convert BLOCKED, SKIPPED or NOT_RUN to PASS. Keep automation infrastructure failures distinct from application defects.

## Priority and severity
**Test priority** is the order in which a test should be executed (risk/business importance). Suggested P0–P3:
- P0: critical business path / release gate.
- P1: high-impact core behavior.
- P2: normal functional coverage.
- P3: low-risk or cosmetic coverage.

**Defect severity** describes impact; **defect priority** describes urgency/order of fixing. They are related but not interchangeable. Agree definitions with the client. Suggested severity:
- Critical: broad outage, data loss/corruption, major security exposure or core service unusable.
- High: major function unusable with no reasonable workaround.
- Medium: function impaired, limited impact or workaround exists.
- Low: minor/cosmetic issue with little business impact.

## Proof and evidence rules
- Use unique Evidence IDs and link them to Test Case and Defect IDs.
- Capture timestamp, timezone, build, environment and browser/device.
- Screenshots should show relevant state without exposing credentials, tokens or personal data.
- For UI failures, include screenshot and video/trace where useful.
- For API failures, include sanitized request, response, status code, headers relevant to diagnosis and correlation ID.
- For database failures, include sanitized query reference and relevant output; never include secrets or unmasked personal records.
- For performance, preserve the JTL, workload settings, environment details and dashboard; state that results apply only to that run.
- Preserve original raw artifacts; do not edit evidence to make a result appear successful.

## Sign-off controls
QA sign-off is a recommendation against agreed exit criteria, not a guarantee that no defects exist. The final Go/No-Go is owned by the named release authority. Record explicit approval, accepted risks, approver and timestamp. A verbal promise or silence should not be treated as formal sign-off without a documented project rule.
