# JMeter performance testing demo

This test plan targets the local synthetic sample API only by default.

## Safety
Only test systems you own or have explicit written authorization to test. Agree on a test window, workload and stop conditions before targeting any shared environment. A localhost run is a functional demonstration, not a capacity benchmark.

## Run a small smoke profile
Start the sample app first, then run:

```bash
jmeter -n -t performance/jmeter/products-api.jmx -Jhost=127.0.0.1 -Jport=3000 -Jthreads=2 -Jrampup=2 -Jduration=15 -l results.jtl -e -o jmeter-report
```

## Plan coverage
- Configurable virtual users, ramp-up and duration
- HTTP defaults and JSON accept header
- GET /health and GET /api/products
- HTTP response-code assertions
- CLI execution and HTML report generation

Increase load gradually only on an authorized test environment. Record machine specifications, application version, workload assumptions and monitoring data before interpreting results.
