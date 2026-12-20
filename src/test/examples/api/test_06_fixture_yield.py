"""Move the "with" block into the fixture.

In fixture_06_httpbin_session.py try "return session" in place of
"yield session". Put breakpoints in requests.Session.close and
requests.Session.request. Run test_get. Which came first?

With return we leave the block before the test starts. The request
may still work after close(). Put yield back and try again.
This time pytest gives the session to the test and resumes the fixture
afterwards. Even if the test fails, we leave the block and close the session.
"""
# pylint: disable=missing-function-docstring
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema

pytestmark = mark.examples


class TestApiLevelSix:
    def test_get(self, httpbin_session):
        schema = read_schema('get.json')

        response = httpbin_session.get('/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self, httpbin_session):
        schema = read_schema('patch.json')

        response = httpbin_session.patch('/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Try the missing file again and watch the breakpoint in Session.close.
# Put 'get.json' back. Now expect 201 in test_get and run it with Allure
# as shown in the README.
#
# Can you find the full URL, response body and schema in the report
# without running the test again?
