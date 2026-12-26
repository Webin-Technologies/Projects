# QA Execution Summary — Report Template

> Complete this document only from verified execution artifacts. Blank or unexecuted suites must remain NOT RUN.

## Run metadata
- Project / release:
- Commit / build:
- Date/time and timezone:
- Environment / OS:
- Browser / device / OS versions:
- Database version:
- JMeter version and workload (if run):
- Report prepared by / reviewed by:

## Execution summary

| Suite | Designed cases / checks | Executed | Passed | Failed | Blocked | Skipped | Not run | Evidence |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Manual QA | 14 | | | | | | | Completed execution log |
| Playwright | 3 | | | | | | | HTML report and JUnit XML |
| Selenium | 2 | | | | | | | JUnit XML |
| REST Assured | 6 | | | | | | | JUnit XML |
| JDBC / PostgreSQL | 2 | | | | | | | JUnit XML and DB output |
| Appium Android | 1 session smoke | | | | | | | JUnit XML and device details |
| JMeter | 2 samplers | | | | | | | JTL and HTML dashboard |

## Metrics and definitions
- Pass rate = Passed / (Passed + Failed). Exclude blocked, skipped and not-run.
- Execution completion = Executed / Planned. Define treatment of skipped separately.
- Requirement coverage = requirements with mapped test cases / in-scope requirements.
- Performance values must be copied from a real JTL and include workload/environment context.

## Performance observations

| Metric | Actual value | Unit / context |
|---|---:|---|
| Total samples | | |
| Throughput | | requests/sec |
| Average latency | | ms |
| p90 / p95 / p99 | | ms |
| Error rate | | % and response codes |
| CPU / memory | | Host measurement |

## Defects, risks and exclusions
List verified defect IDs, severity, priority, owner, status, retest build and evidence. Do not list hypothetical defects as found defects. Identify all untested areas, blockers and accepted risks.

## QA recommendation
- [ ] Ready
- [ ] Ready with accepted risks
- [ ] Not ready

Rationale and evidence links:

## Approval
| Role | Name | Decision | Date / timezone |
|---|---|---|---|
| QA Lead | | Recommendation | |
| Engineering Lead | | Review | |
| Product Owner | | Acceptance | |
| Release Owner | | Go / No-Go | |
