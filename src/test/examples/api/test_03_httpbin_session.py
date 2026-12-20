# pylint: disable=missing-function-docstring
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema
from src.test.examples.api.session_03_httpbin import HttpbinSession

pytestmark = mark.examples


class TestApiLevelThree:
    """What if you had your own API and could simply call session.patch('/patch')?

    You'd still have autocomplete for get and patch, just as you do with requests.
    And how many times would you have to type BASE_URL in your tests?
    Beautiful, isn't it?

    Take a look at HttpbinSession and see where the domain has gone.
    And while we're at it, let's move all that file reading into read_schema."""

    def test_get(self):
        schema = read_schema('get.json')

        with HttpbinSession() as session:
            response = session.get('/get', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        schema = read_schema('patch.json')

        with HttpbinSession() as session:
            response = session.patch('/patch', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
