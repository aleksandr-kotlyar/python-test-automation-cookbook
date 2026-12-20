# pylint: disable=missing-function-docstring
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema

pytestmark = mark.examples


class TestApiLevelFour:
    """We've made our API quite convenient to use. Can we make it even more convenient?

    Take a look at the previous two tests. How many times did you write
    "with HttpbinSession() as session"? And how many times are you going to
    write it if you have a hundred tests?

    What if you could simply ask for httpbin_session in your test?
    Have a look at the pytest fixture. It opens the session once and closes it
    at the end of the test run. Keep in mind that the tests share the cookies too."""

    def test_get(self, httpbin_session):
        schema = read_schema('get.json')

        response = httpbin_session.get('/get', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self, httpbin_session):
        schema = read_schema('patch.json')

        response = httpbin_session.patch('/patch', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
