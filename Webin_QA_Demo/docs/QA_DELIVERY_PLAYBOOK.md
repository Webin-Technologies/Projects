# QA Delivery Playbook

This playbook describes a repeatable delivery process for a client engagement. Tailor it to the client's SDLC, risk profile, tools and contract; it is not a claim that every activity has already been executed in this demo.

## 1. Discovery and requirement analysis
- Understand business goals, users, critical workflows and release constraints.
- Review user stories, acceptance criteria, designs, API contracts and architecture.
- Identify ambiguity, dependencies, external systems, data sensitivity and non-functional expectations.
- Record assumptions, questions, risks and out-of-scope items.
- Define entry/exit criteria and a shared definition of done.

**Output:** discovery notes, requirement questions, initial risk register and agreed scope.

## 2. Test strategy and planning
- Select test levels: component, API, UI, integration, database, mobile and performance as relevant.
- Prioritize by business impact, likelihood, change size and failure detectability.
- Define environments, browsers/devices, test data, access, tooling and ownership.
- Estimate effort with explicit assumptions and dependencies.
- Agree reporting cadence, defect severity/priority model and escalation route.

**Output:** test strategy, test plan, estimate, environment/data plan and milestone schedule.

## 3. Test design and traceability
- Derive positive, negative, boundary, state-transition and exploratory scenarios.
- Map each requirement and risk to tests.
- Identify reusable test data and cleanup needs.
- Review scenarios with product, engineering and business stakeholders.
- Keep manual checks where automation would be brittle or low-value.

**Output:** reviewed test cases, traceability matrix and exploratory charter.

## 4. Automation engineering
- Automate stable, repeatable and high-value regression paths first.
- Keep test code readable, modular and independent of execution order.
- Externalize environment configuration and test data.
- Keep credentials in approved secret stores; never commit secrets.
- Capture actionable logs, screenshots, traces and machine-readable results.
- Review flakiness and maintenance cost; do not hide failures with broad retries.

**Output:** version-controlled automation, setup guide, CI integration and diagnostics.

## 5. Execution and defect management
- Record build, commit, environment, browser/device, test data and run time.
- Classify each test as PASSED, FAILED, BLOCKED, SKIPPED or NOT_RUN.
- For failures, capture reproducible steps, expected/actual result, evidence, logs and impact.
- Triage with engineering; link defects to affected requirements and tests.
- Re-test fixes and run targeted regression.
- Separate product defects from environment, data and automation failures.

**Output:** execution log, defect register, evidence and retest status.

## 6. Reporting and release recommendation
Report:
- Scope planned versus executed
- Requirement/risk coverage and exclusions
- Counts by status; pass rate only for executed tests
- Open defects by severity and business impact
- Environment limitations, flaky tests and blocked areas
- Relevant performance observations from actual workload evidence
- Residual risks and recommended next actions

Use one of three explicit recommendations:
- **Ready:** agreed exit criteria met; no unacceptable known risk.
- **Ready with accepted risks:** remaining risks are documented and explicitly accepted by the authorized owner.
- **Not ready:** critical coverage is missing, a release-blocking defect remains, or evidence is insufficient.

QA provides evidence and a recommendation; the accountable product/release owner makes the release decision.

## 7. Handover and continuous improvement
- Deliver source, execution instructions, reports, known limitations and open issues.
- Walk through the framework and support the receiving team.
- Review escaped defects, flaky tests, cycle time and maintenance burden.
- Agree next sprint's quality improvements.

## Operating principles
1. Evidence over assertion.
2. Risk-based coverage over test-count vanity.
3. Reproducibility over screenshots without context.
4. Honest NOT_RUN / BLOCKED statuses over implied success.
5. Automation as an engineering product, not a one-off script.
6. Early communication of risks and estimate changes.
