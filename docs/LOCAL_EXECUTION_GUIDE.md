# Local VS Code Execution Guide

This guide walks through running every demo module locally on Windows, macOS or Linux.

## 1. Prerequisites

Install:
- VS Code
- Node.js 20 or newer
- JDK 17
- Maven 3.9 or newer
- Apache JMeter 5.6 or newer (performance module only)
- Google Chrome or Chromium (Selenium and Playwright)

Verify in a new VS Code terminal:

```bash
node --version
npm --version
java -version
mvn -version
```

On Windows, restart VS Code after installing software so PATH changes are picked up.

## 2. Clone and open the repository

```bash
git clone https://github.com/Webin-Technologies/Projects.git
cd Projects
code .
```

If `code .` is not recognized, use VS Code → File → Open Folder and select the cloned `Projects` folder.

## 3. Start the sample application

Open Terminal 1:

```bash
cd sample-app
npm start
```

Keep this terminal running. The app uses port 3000.

Check in your browser:
- Storefront: http://localhost:3000
- Health: http://localhost:3000/health
- Products API: http://localhost:3000/api/products

Expected health response: JSON containing `"status":"ok"`.

## 4. Run Playwright UI tests

Open Terminal 2 from the repository root:

```bash
cd ui-automation/playwright
npm install
npx playwright install chromium
npm test
```

Open the HTML report after execution:

```bash
npx playwright show-report
```

The Playwright config starts the sample app automatically if one is not already listening. If Terminal 1 is already running it reuses that server.

## 5. Run Selenium UI tests

Keep the sample app running. Open Terminal 3 from repository root:

```bash
cd ui-automation/selenium
mvn test
```

Selenium Manager attempts to resolve a compatible ChromeDriver. Ensure Chrome is installed and the machine can download the driver if it is not cached.

## 6. Run REST Assured API tests

Keep the sample app running. Open Terminal 4 from repository root:

```bash
cd api-testing
mvn test
```

The tests cover health, product listing, product creation, invalid input and a missing product.

## 7. Run the JMeter performance plan

Install JMeter and ensure the `jmeter` command is on PATH. Keep the sample app running.

From repository root, start with the low-volume local smoke test:

```bash
jmeter -n -t performance/jmeter/products-api.jmx -Jhost=127.0.0.1 -Jport=3000 -Jthreads=2 -Jrampup=2 -Jduration=15 -l results.jtl -e -o jmeter-report
```

Open `jmeter-report/index.html` after the run.

Only test systems you own or have explicit written authorization to test. Do not point the load plan at a public or client environment without written approval, a scheduled test window, agreed workload and stop conditions. A localhost run is a functional demo, not a capacity benchmark.

## 8. Common troubleshooting

- **Port 3000 already in use:** stop the other process or use a separate port and update the test base URL consistently.
- **Java not found:** install JDK 17 and set JAVA_HOME/PATH, then restart VS Code.
- **mvn not found:** install Maven and add its bin directory to PATH.
- **Playwright browser missing:** run `npx playwright install chromium` from `ui-automation/playwright`.
- **Selenium driver issue:** confirm Chrome is installed and Selenium Manager can access the driver download service.
- **Tests cannot connect:** verify the sample app health URL before starting the test suite.

## 9. Evidence and reporting

Save actual console output, Playwright HTML reports, Maven Surefire reports and JMeter result files for each run. Record the date, commit, machine/environment, test command and outcome. Never publish fabricated pass rates, throughput, latency or client results.
