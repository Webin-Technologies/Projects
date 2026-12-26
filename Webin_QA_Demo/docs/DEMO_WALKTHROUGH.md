# Practical Demo Walkthrough

## Preparation
- Pull the target commit and record its SHA.
- Install the documented runtime prerequisites.
- Start the sample app and verify its health endpoint.
- Run each supported suite independently before the walkthrough.
- Retain raw outputs and generated reports; do not rely on screenshots alone.
- If a suite cannot be run, label it NOT RUN and explain why.

## Walkthrough sequence
1. **Business context:** Explain the sample storefront, user journeys and key risks.
2. **Test design:** Show the plan, scenario matrix, defect template and traceability.
3. **UI automation:** Run Playwright and Selenium; explain assertions and diagnostics.
4. **API automation:** Run REST Assured and show request/response assertions.
5. **Database lab:** Start PostgreSQL, apply the schema and run JDBC checks. Clarify that this is independent of the in-memory API data.
6. **Mobile:** Explain the Appium Android session smoke and the manual iOS checklist; do not present these as full mobile product coverage.
7. **Performance:** Review the JMeter plan and explain workload assumptions. Run only against an owned or explicitly authorized target.
8. **Reporting:** Feed real artifacts to the report generator and inspect summary, test details and performance sheets.
9. **QA decision:** Review residual risks, exclusions, defects and exit criteria.

## Commands
Use the suite-specific commands in the main project README. For reporting:

```bash
python -m pip install -r reports/requirements.txt
python reports/generate_reports.py --artifacts test-results --output reports/generated --commit <commit-sha> --environment "<actual environment>"
```

## Evidence checklist
- [ ] Commit SHA and timestamp
- [ ] Environment and application build
- [ ] Exact command and suite
- [ ] Raw test result artifacts
- [ ] Failure logs and relevant screenshots/traces
- [ ] Defect IDs and retest evidence
- [ ] Generated Word/PDF/Excel reports
- [ ] Explicit NOT_RUN / BLOCKED areas

## Do not claim
- Client delivery experience from this synthetic project
- A pass rate without executed test results
- Performance capacity or SLA from an unreviewed JMeter plan
- Full iOS or app-specific Android automation
- PostgreSQL-backed API persistence
- A green CI result without inspecting the actual workflow run
