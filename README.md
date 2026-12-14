# QA Automation Framework

[![Automated Tests](https://github.com/AlexMag-QA/Saucedemo-automation-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/AlexMag-QA/Saucedemo-automation-framework/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![pytest](https://img.shields.io/badge/pytest-9.1.1-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.45.0-green)
![Playwright](https://img.shields.io/badge/Playwright-1.63.0-green)
![Docker](https://img.shields.io/badge/Docker-enabled-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-CI-red)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)

## Project Overview

A Python-based QA automation portfolio project demonstrating
UI, REST API and database testing with a layered framework
architecture, containerized test execution and CI pipelines.

The framework is designed to demonstrate practical QA
automation engineering skills, including reusable test
components, test data isolation, reporting, parallel CI
execution and test reliability improvements.

## Key Highlights

- 50 collected test cases across four test suites.
- 22 regression tests successfully executed in Jenkins.
- Selenium and Playwright browser automation.
- REST API testing with Requests and Pydantic.
- PostgreSQL testing with transaction rollback.
- Page Object Model, API Client and Repository patterns.
- Docker-based browser test execution.
- Jenkins and GitHub Actions pipelines.
- Allure reports and JUnit XML results.
- Centralized configuration and HTTP timeouts.
- Failure screenshots and Playwright traces.
- CI reliability improvements and dependency caching.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Test Framework | pytest |
| UI Automation | Selenium WebDriver, Playwright |
| API Testing | Requests, Playwright APIRequestContext |
| Schema Validation | Pydantic |
| Database | PostgreSQL, Psycopg |
| Configuration | python-dotenv, environment variables |
| Containerization | Docker, Docker Compose |
| CI | Jenkins, GitHub Actions |
| Reporting | Allure, JUnit XML |
| Version Control | Git, GitHub |

## Test Applications

| Application | Testing Purpose |
|---|---|
| [SauceDemo](https://www.saucedemo.com/) | UI and end-to-end testing |
| [JSONPlaceholder](https://jsonplaceholder.typicode.com/) | REST API and CRUD testing |
| [DummyJSON](https://dummyjson.com/) | Authentication and protected API endpoints |
| PostgreSQL | Database validation and transaction testing |
| Local HTML resources | Browser interaction scenarios |

JSONPlaceholder simulates write operations rather than
persisting changes to a real database.

## Test Coverage

| Test Suite | Collected Tests | Regression Tests |
|---|---:|---:|
| REST API | 27 | 8 |
| Selenium UI | 12 | 5 |
| Database | 6 | 6 |
| Playwright | 5 | 3 |
| **Total** | **50** | **22** |

Counts are based on recorded pytest collection results.

The latest verified Jenkins regression run completed
successfully with 22 passed tests.

### Selenium UI Testing

- Successful and invalid authentication.
- Product and shopping cart interactions.
- Shopping cart state validation.
- End-to-end checkout flow.
- Alerts and iFrames.
- Multiple browser windows and tabs.
- Hover actions and dropdown interactions.
- Chrome and Firefox support.
- Explicit waits and headless execution.

### REST API Testing

- GET, POST, PUT, PATCH and DELETE requests.
- Positive and negative API scenarios.
- HTTP status code and response header validation.
- Query parameter filtering.
- Bearer token authentication.
- Missing and invalid token scenarios.
- Pydantic response schema validation.
- Parameterized tests.
- Centralized connection and read timeouts.
- Selective retry logic for transient request failures.

### Database Testing

- Existing and nonexistent user validation.
- Parameterized SQL queries.
- SELECT, INSERT and UPDATE operations.
- Database result validation.
- Repository-based database access.
- Automatic transaction rollback.
- Test data isolation.

### Playwright Testing

- Successful and invalid login.
- Page Object Model implementation.
- REST API testing using APIRequestContext.
- Network request interception.
- API response mocking.
- Chromium execution.
- Screenshots and traces on failure in Jenkins.

## Project Structure

```text
QA_Automation_Framework/
|-- .github/
|   `-- workflows/
|       `-- tests.yml
|-- api/
|   |-- auth_client.py
|   `-- posts_client.py
|-- config/
|   |-- api_settings.py
|   `-- settings.py
|-- data/
|-- database/
|   |-- init.sql
|   `-- users_repository.py
|-- locators/
|-- models/
|   `-- post_model.py
|-- pages/
|   |-- base_page.py
|   |-- playwright/
|   `-- Selenium page objects
|-- tests/
|   |-- api/
|   |-- db/
|   |-- playwright/
|   |-- resources/
|   |-- conftest.py
|   `-- Selenium test modules
|-- utils/
|-- .dockerignore
|-- .env.example
|-- .gitignore
|-- compose.yaml
|-- Dockerfile
|-- Dockerfile.playwright
|-- Jenkinsfile
|-- pytest.ini
|-- requirements.txt
`-- README.md
```

## Framework Architecture

The framework separates test scenarios, configuration,
test data and technical implementation.

### Selenium Layer

```text
Tests
  |
Page Objects + Locators
  |
BasePage
  |
Selenium WebDriver
  |
Web Application
```

Page Objects encapsulate page-specific actions.

BasePage provides reusable browser operations, while
the browser factory manages WebDriver creation.

### API Layer

```text
Tests
  |
API Clients
  |
Requests / Session
  |
REST API
```

API clients encapsulate reusable HTTP operations.
Pydantic models provide response schema validation.

Selected tests also use direct HTTP requests to
validate specific API behavior.

### Database Layer

```text
Tests
  |
UsersRepository
  |
Psycopg
  |
PostgreSQL
```

The repository encapsulates reusable SQL operations.

Database fixtures manage connections, cursors,
transaction rollback and resource cleanup.

### Playwright Layer

```text
UI Tests --> Page Objects --> Playwright Browser
API Tests --> APIRequestContext --> REST API
```

Playwright also provides network interception and
response mocking for technical test scenarios.

## Getting Started

### Prerequisites

- Python 3.14 for the main local and CI environment.
- Git.
- Chrome or Firefox for local Selenium tests.
- Playwright Chromium for local Playwright tests.
- PostgreSQL 16 for database tests.
- Docker and Docker Compose for containerized execution.

The Playwright Docker image provides its own
Python and browser runtime.

### Installation

Clone the repository:

```bash
git clone https://github.com/AlexMag-QA/Saucedemo-automation-framework.git
cd Saucedemo-automation-framework
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Install Playwright Chromium:

```bash
python -m playwright install chromium
```

On Linux, browser system dependencies may also
be required:

```bash
python -m playwright install --with-deps chromium
```

## Database Configuration

Create a local `.env` file using `.env.example`
as a template.

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=qa_training
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace the placeholder password with your local
database password.

PostgreSQL must be running before executing
database tests.

Initialize the test database using:

```bash
psql -h localhost -U postgres -d qa_training -f database/init.sql
```

The database must exist before running this command.

Use a dedicated test database, not a production database.

The local `.env` file is excluded from Git.

Jenkins retrieves the database password through
Jenkins Credentials.

## Running Tests

### Selenium UI Tests

```bash
pytest tests --ignore=tests/api --ignore=tests/db --ignore=tests/playwright --headless
```

### Browser and Environment Options

| Option | Description |
|---|---|
| `--selenium-browser` | Select Chrome or Firefox for Selenium |
| `--headless` | Run Selenium in headless mode |
| `--browser` | Select a Playwright browser |
| `--headed` | Run Playwright with a visible browser |
| `--env` | Select the configured test environment |

Run local Selenium tests in Firefox:

```bash
pytest tests --ignore=tests/api --ignore=tests/db --ignore=tests/playwright --selenium-browser firefox --headless
```

Run Playwright tests with a visible Chromium browser:

```bash
pytest tests/playwright --browser chromium --headed
```

Local Selenium execution supports Chrome and Firefox.
The Docker Compose Selenium service uses Chrome.
Playwright CI execution uses Chromium.

### REST API Tests

```bash
pytest tests/api
```

### Database Tests

```bash
pytest tests/db
```

### Playwright Tests

```bash
pytest tests/playwright --browser chromium
```

### Smoke Tests

Run a specific smoke suite:

```bash
pytest tests/api -m smoke
```

### Regression Tests

Run a specific regression suite:

```bash
pytest tests/api -m regression
```

### Negative Tests

```bash
pytest tests/api -m negative
```

### Technical Playwright Tests

```bash
pytest tests/playwright -m technical --browser chromium
```

### Test Collection

```bash
pytest --collect-only -q
```

## Pytest Markers

| Marker | Purpose |
|---|---|
| `smoke` | Critical application functionality |
| `regression` | Selected regression scenarios |
| `negative` | Negative test scenarios |
| `technical` | Framework and Playwright capabilities |

Markers can overlap. Not every test is assigned
to the regression suite.

Strict marker validation is enabled in `pytest.ini`.

## Docker Execution

Docker Compose provides containerized Selenium
and Playwright test execution.

Run Selenium regression tests:

```bash
docker compose run --rm tests pytest tests -m regression --ignore=tests/api --ignore=tests/db --ignore=tests/playwright --headless
```

Build the Playwright image:

```bash
docker compose build playwright
```

Run Playwright regression tests:

```bash
docker compose run --rm playwright pytest tests/playwright -m regression --browser chromium
```

Clean up Docker Compose resources:

```bash
docker compose down
```

The dedicated Playwright Dockerfile installs Python
dependencies during image construction.

Docker layer caching avoids reinstalling unchanged
dependencies on subsequent builds.

## Continuous Integration

### Jenkins

The Jenkins pipeline includes:

1. Report directory preparation.
2. Source code checkout with retry logic.
3. Virtual environment and dependency installation.
4. PostgreSQL container initialization.
5. Smoke or regression suite selection.
6. Parallel execution of API, Selenium, database
   and Playwright test suites.
7. JUnit and Allure report generation.
8. Artifact archiving.
9. Container and network cleanup.

```text
Checkout
   |
Environment Setup
   |
Database Initialization
   |
Test Suite Selection
   |
   +-- API Tests --------+
   +-- Selenium Tests ---+
   +-- Database Tests ---+
   +-- Playwright Tests -+
                         |
                    Test Reports
                         |
                       Cleanup
```

Jenkins supports manual smoke and regression
execution and scheduled nightly regression runs.

### GitHub Actions

The workflow defines four independent jobs:

- API tests.
- Selenium UI tests.
- Database tests.
- Playwright tests.

| Trigger | Test Suite |
|---|---|
| Push to main | Smoke |
| Pull request to main | Smoke |
| Scheduled run at 02:00 UTC | Regression |
| Manual workflow dispatch | Regression |

PostgreSQL is provided as a service container.

JUnit XML results are uploaded as workflow artifacts.
Selenium failure screenshots and logs are uploaded
when the UI job fails.

Workflow configuration is available in
`.github/workflows/tests.yml`.

## Test Reporting

### JUnit XML

Example API test execution with XML reporting:

```bash
pytest tests/api -m regression --junitxml=reports/api-results.xml
```

### Allure

Generate Allure test results:

```bash
pytest tests/api -m regression --alluredir=allure-results/api
```

Open the results using an installed Allure CLI:

```bash
allure serve allure-results/api
```

Jenkins combines Allure results from all four
test suites into a single report.

### Playwright Failure Artifacts

```bash
pytest tests/playwright --browser chromium --screenshot only-on-failure --tracing retain-on-failure --output reports/playwright-artifacts
```

Open a recorded Playwright trace:

```bash
python -m playwright show-trace path/to/trace.zip
```

Generated reports, logs, screenshots and local
environment files are excluded from Git.

## Engineering Highlights

### CI Performance Optimization

Playwright dependencies were moved from runtime
installation to a dedicated Docker image.

This enables Docker layer caching and reduces
repeated dependency installation.

Recorded Jenkins benchmark:

| Metric | Before | After | Reduction |
|---|---:|---:|---:|
| Total pipeline duration | 116 s | 39 s | 66.4% |
| Parallel test stage | 89 s | 22 s | 75.3% |

These measurements represent two observed builds,
not guaranteed execution times.

Actual performance depends on network conditions,
external services and runner resources.

### Pipeline Reliability

- Source checkout retry mechanism.
- Global pipeline timeout.
- Checkout and test stage timeouts.
- PostgreSQL readiness timeout.
- Concurrent build prevention.
- Report generation after test failures.
- Best-effort infrastructure cleanup.

Retry behavior was verified using a simulated
temporary checkout failure in Jenkins Replay.

### Test Reliability

- Centralized HTTP connection timeout: 5 seconds.
- Centralized HTTP read timeout: 10 seconds.
- Playwright API timeout: 15 seconds.
- Selective retry logic for transient GET failures.
- Explicit API response assertions.
- API request context cleanup.
- Database transaction rollback.

## Known Limitations

- Public demo applications and APIs are external
  dependencies and may be temporarily unavailable.
- Network conditions can affect test reliability.
- Regression markers select a subset of collected tests.
- JSONPlaceholder write operations are simulated.
- Jenkins and GitHub Actions use different execution
  environments and reporting configurations.

## Project Status

This is an educational QA automation portfolio project
demonstrating practical test automation, framework
architecture, CI integration, containerization,
reporting and reliability engineering.

Latest verified Jenkins regression result:

```text
API:         8 passed
Selenium:    5 passed
Database:    6 passed
Playwright:  3 passed
--------------------
Total:      22 passed

Build status: SUCCESS
```

## Author

Alex

[GitHub Profile](https://github.com/AlexMag-QA)
