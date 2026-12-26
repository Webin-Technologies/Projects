# Performance Testing with JMeter

The plan targets the local demo API only. Install Apache JMeter 5.6+ and start the sample app on port 3100.

Example conservative local smoke run:

```bash
jmeter -n -t products-api.jmx -Jhost=127.0.0.1 -Jport=3100 -Jthreads=2 -Jrampup=2 -Jduration=20 -l results.jtl -e -o html-report
```

Review results.jtl and the HTML dashboard. Record throughput, average/median/p90/p95/p99 latency, error percentage, response codes, CPU/memory context and environment. No benchmark numbers or SLA thresholds are supplied. Start small and increase load gradually. Never target a third-party or production system without explicit written authorization and an agreed test window.
