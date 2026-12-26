# Defect Report Template

## Defect identification
- **Defect ID:** [BUG-XXX]
- **Title:** [Module] Short, specific description
- **Requirement / Test Case:** [REQ-ID / TC-ID]
- **Environment:** [QA / UAT / Staging; URL or deployment]
- **Build / Commit:** [version and SHA]
- **Browser / Device / OS:** [exact versions]
- **Reported by / Date:** [name, timezone-aware timestamp]
- **Owner:** [team/person]

## Classification
- **Severity:** Critical / High / Medium / Low
- **Priority:** P0 / P1 / P2 / P3
- **Type:** Functional / UI / API / Data / Performance / Security / Compatibility / Automation / Environment
- **Reproducibility:** Always / Intermittent / Once / Unable to reproduce
- **Status:** New / Triaged / Assigned / In Progress / Fixed / Ready for Retest / Retest Failed / Reopened / Deferred / Rejected / Closed

## Preconditions and test data
[State account role, data setup, feature flags, permissions and any dependencies. Mask secrets and personal data.]

## Steps to reproduce
1. [Exact action]
2. [Exact action]
3. [Exact action]

## Expected result
[What should happen, linked to acceptance criteria.]

## Actual result
[What happened, including exact error text or response code.]

## Impact
[User/business impact, affected workflow, scope and workaround if known.]

## Evidence
- Screenshot / screen recording: [evidence ID and secure link]
- Console / application logs: [evidence ID and secure link]
- Network / HAR / API request-response: [sanitized evidence ID and link]
- Database evidence: [query reference and sanitized output; never expose credentials or sensitive records]
- Timestamp / correlation ID: [value]
- Attachments: [list]

## Retest
- **Fix build:** [version / commit]
- **Retested by / date:** [name / timestamp]
- **Retest result:** Pass / Fail / Blocked
- **Regression scope:** [related tests executed]
- **Retest evidence:** [evidence IDs]
- **Closure decision:** [Closed / Reopened / Deferred with rationale]

## Triage notes and decisions
[Record severity/priority rationale, owner, target fix version, accepted risk or deferral approver.]
