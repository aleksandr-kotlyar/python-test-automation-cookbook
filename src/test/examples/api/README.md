# Evolution of API Tests in Python

How many lines would you copy from a GET test to write a PATCH test?
Start with level 1 and compare each pair of files. The two checks stay the
same throughout the lesson. We expect HTTP 200 and a response that matches
the [GET schema](../../resources/get.json) or the [PATCH schema](../../resources/patch.json).

| Level | Try it | What changes? |
|---|---|---|
| 01 | [Direct requests](test_01_direct_requests.py) | Read the schema, send a request and check the status before parsing JSON. |
| 02 | [Base URL](test_02_base_url.py) | Move the repeated hostname into one constant. |
| 03 | [HTTP session](test_03_httpbin_session.py) | Let [HttpbinSession](session_03_httpbin.py) build the URL and [read_schema](schema.py) load the file. |
| 04 | [Session fixture](test_04_session_fixture.py) | Let a [pytest fixture](fixture_04_httpbin_session.py) open and close the shared session. |
| 05 | [Manual Allure attachments](test_05_manual_allure.py) | Add the schema, URL and response to each test's report. |
| 06 | [Reporting helpers](test_06_allure_helpers.py) | Move the repeated attachments into a request method and a [schema loader](../../api_helpers.py). |
| 07 | [Automatic logging](test_07_allure_session.py) | The [fixture](fixture_07_allure_httpbin_session.py) now gives you an [AllureHttpbinSession](session_07_allure_httpbin.py). Its [decorator](../../../main/allure_helpers.py) records the request and response. |

## Run the examples

Follow the [Python setup](../../../../README.md#quick-start) and run these
commands from the repository root. The examples send live requests to
`https://httpbin.org`. Use `-m examples` to opt in. The default CI run skips them.

Try level 2 first. You should see `2 passed`.

```bash
pytest -m examples src/test/examples/api/test_02_base_url.py
```

Run all seven levels. Expect `14 passed` when httpbin returns the expected responses.

```bash
pytest -m examples src/test/examples/api --alluredir=reports/api
```

## Compare the reports

With the Allure CLI installed, run `allure serve reports/api`. Open the PATCH
results for levels 5, 6 and 7. Levels 5 and 6 show the same three attachments.
Which lines disappeared from the test? At level 7, open the request attachment
to see the curl command and headers. Use public test data for this example.
