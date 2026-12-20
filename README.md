# Python and GitLab CI/CD Testing Cookbook

Practical examples for building CI/CD-based QA automation workflows with Python, pytest, GitLab CI, Docker, Allure, Slack notifications, and Azure Pipelines.

This repository is a cookbook of reusable examples and patterns for QA engineers, SDETs, and QA leads who want to integrate automated tests, quality checks, reports, and notifications into delivery pipelines.

## What this project covers

- Python test execution with pytest
- GitLab CI jobs for automated test runs
- Dockerized Selenium execution
- Slack notifications from CI and pytest
- Allure reporting and logging examples
- Code quality checks with pylint and Black
- Test parametrization patterns
- Multi-thread execution examples
- Sitemap status checking
- Azure Pipelines pytest execution

## Scope

This is not a single production-ready test framework.

It is a collection of independent CI/CD testing examples that can be reused, adapted, or combined in real QA automation projects.

## Quick start

With a stable release of Python 3.15 and pip installed, run these commands from the repository root.

```bash
python3.15 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
pytest src/test/test_api.py
```

Expect `2 passed`. Pytest runs the same test for `GET /get` and `PATCH /patch`.
The [`httpbin` fixture](fixtures_session.py) gives the test a stub whose `request()`
method returns a predefined JSON payload for each case. The test validates each
payload against its [JSON schema](src/test/resources). The run makes no network
requests, opens no browser, and downloads no course files.

### Generate your first Allure report

With the virtual environment active and the [Allure 2 CLI](https://allurereport.org/docs/v2/install/)
installed, run the same two cases again. The dedicated results directory is
cleared before the run so the report only contains these two cases.

```bash
pytest src/test/test_api.py --alluredir=reports/quick-start-results --clean-alluredir
allure generate reports/quick-start-results --output reports/quick-start-report --clean
allure open reports/quick-start-report
```

## Next recipes

| Recipe                                                                              | What it demonstrates                                                                                 |
|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| [Evolution of API Tests in Python](src/test/examples/api/README.md)                 | Ten questions about the same two API tests. Try each experiment, then write a POST test of your own. |
| [Pytest in GitLab CI](E2EGITLABCI.md#first-example-install-dependencies-in-the-job) | Running automated tests inside GitLab pipelines                                                      |
| [GitLab CI/CD and Docker](E2EGITLABCI.md)                                           | Moving from basic jobs to Docker images, schedules, variables, and parallel test pipelines           |
| [GitLab artifacts](.gitlab/pytest.yml)                                              | Saving test results for downstream jobs                                                              |
| [Slack notifications](.gitlab/.gitlab-ci.yml)                                       | Examples of pipeline and test notifications                                                          |
| [Selenium in Docker](E2EGITLABCI.md#simple-selenium-service-job)                    | Running browser tests with a Selenium service                                                        |
| [Allure reporting in CI](.gitlab/allure.yml)                                        | Publishing Allure reports from GitLab CI                                                             |
| [Code quality checks](.gitlab/linter.yml)                                           | Running lint checks in CI with [`requirements-lint.txt`](requirements-lint.txt)                      |
| [Azure Pipelines](azure-pipelines.yml)                                              | Running pytest in Azure Pipelines                                                                    |
| [Sitemap checking](src/test/test_multiprocessor.py)                                 | Checking links and HTTP statuses                                                                     |

## Design goals

- keep test feedback close to the delivery pipeline
- make test results visible and actionable
- provide reusable CI/CD examples for QA automation teams
- demonstrate local and CI execution patterns
- combine tests, quality checks, reports, and notifications
