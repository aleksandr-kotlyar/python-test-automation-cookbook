# Evolution of API Tests in Python

Start with level 1. Compare the GET and PATCH tests, then try the exercise
at the end of the file. Some tests will fail on purpose. Undo your changes
before moving on.

| Level | Question                                                                              |
|-------|---------------------------------------------------------------------------------------|
| 01    | [How would you write your first two API tests?](test_01_direct_requests.py)           |
| 02    | [What if the domain changes tomorrow?](test_02_base_url.py)                           |
| 03    | [How many times are you going to type the same thing?](test_03_functions.py)          |
| 04    | [Are you going to write a function for each HTTP method?](test_04_httpbin_session.py) |
| 05    | [Who's going to create the session?](test_05_fixture_return.py)                       |
| 06    | [And who's going to close it?](test_06_fixture_yield.py)                              |
| 07    | [Your test failed. What happened?](test_07_manual_allure.py)                          |
| 08    | [How many lines of Allure code have you already copied?](test_08_allure_helpers.py)   |
| 09    | [What if you forget to log a response?](test_09_allure_session.py)                    |
| 10    | [What if you have another API to test?](test_10_allure_decorator.py)                  |

<details>
<summary>Technical index and source files</summary>

All ten levels check HTTP 200 and validate the response against the
[GET schema](../../resources/get.json) or the [PATCH schema](../../resources/patch.json).
See [conftest.py](conftest.py) for the fixtures.

| Level | Recipe                                            | What changes?                                                                                                                                                                                                                                |
|-------|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01    | [Direct requests](test_01_direct_requests.py)     | Read the schema, send a request and check the status before parsing JSON.                                                                                                                                                                    |
| 02    | [Base URL](test_02_base_url.py)                   | Move the repeated hostname into one constant.                                                                                                                                                                                                |
| 03    | [Functions](test_03_functions.py)                 | Let `get` and `patch` build the URL. Move file reading into [read_schema](schema.py).                                                                                                                                                        |
| 04    | [HTTP session](test_04_httpbin_session.py)        | Inherit the HTTP methods from `requests.Session`. Set the base URL in [one place](session_04_httpbin.py).                                                                                                                                    |
| 05    | [Fixture with return](test_05_fixture_return.py)  | The [fixture](fixture_05_httpbin_session.py) opens a session for each test. The test closes it.                                                                                                                                              |
| 06    | [Fixture with yield](test_06_fixture_yield.py)    | Move the `with` block into the [fixture](fixture_06_httpbin_session.py) so it closes each session after the test.                                                                                                                            |
| 07    | [Manual attachments](test_07_manual_allure.py)    | Attach the schema, URL and response in each test.                                                                                                                                                                                            |
| 08    | [Helper functions](test_08_allure_helpers.py)     | Call [load_json_resource](../../api_helpers.py) and [attach_response](allure_08_helpers.py) in both tests.                                                                                                                                   |
| 09    | [Automatic logging](test_09_allure_session.py)    | The [fixture](fixture_09_allure_httpbin_session.py) gives you an [AllureHttpbinSession](session_09_allure_httpbin.py). Its `request` method calls `attach_response` for you.                                                                 |
| 10    | [Reusable decorator](test_10_allure_decorator.py) | Follow the [fixture](fixture_10_decorated_httpbin_session.py) to [DecoratedHttpbinSession](session_10_decorated_httpbin.py). It shares [allure_request_logger](../../../main/allure_helpers.py) with [ApiSession](../../../main/session.py). |

</details>

## Run the examples

Follow the [Python setup](../../../../README.md#quick-start) and run these
commands from the repository root. The examples send live requests to
`https://httpbin.org`. Use public test data. The default CI run skips these examples.

> [!WARNING]
> These examples deliberately omit `timeout`. By default, `requests` can wait
> indefinitely for a response. Press Ctrl+C to stop a stalled run. When you
> adapt these examples for your own tests, set connection and read timeouts.

Start with level 1. You should see `2 passed`. Change the filename to try the next level.

```bash
pytest -m examples src/test/examples/api/test_01_direct_requests.py
```

For the experiments at levels 6–10, save the results of each run in a fresh
directory. For example, after changing the expected status at level 6, run
the following commands with the Allure CLI installed.

```bash
pytest -m examples src/test/examples/api/test_06_fixture_yield.py --alluredir=reports/level06
allure serve reports/level06
```

Open the failed GET test. Repeat with level 7, changing both the filename and
the report directory. Compare the attachments.

When you've undone your experiments, run all ten levels together.
Expect `20 passed` when httpbin returns the expected responses.

```bash
pytest -m examples src/test/examples/api --alluredir=reports/api
allure serve reports/api
```

<details>
<summary>Optional exercise after level 4. A second API client</summary>

Add `CatalogSession` next to [HttpbinSession](session_04_httpbin.py).
Use `https://catalog.example` as the base URL. It's a made-up address.
You can check that both clients use the same method without sending a request.

Try this in a Python shell from the project root.

```python
from src.test.examples.api.session_04_httpbin import CatalogSession, HttpbinSession

with CatalogSession() as catalog, HttpbinSession() as httpbin:
    print(catalog.base_url, httpbin.base_url)

print(CatalogSession.request is HttpbinSession.request)
```

You should see two different URLs and `True`.
If you copied `request`, try deleting your copy and run it again.

</details>

## And now it's your turn

You've seen ten different ways to write the same two tests.

Pick a level and write the third one. Send some JSON to `POST /post`.
Check the status code and make sure httpbin sends you the same data back.

Change one value in the response without changing its type. Run the check
again. Would a schema check alone catch the change?

Which level did you pick and why?
