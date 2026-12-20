"""The requests library already provides all these HTTP methods in requests.Session.

Both get and patch in requests.Session call a method named request.
Override it in BaseUrlSession to build the URL, then let super().request
send the request.
HttpbinSession supplies the domain.

Use "with" just as you did when you opened the schema file.
When we leave the block, Session.__exit__ calls close(), even if
the request failed.
"""
# pylint: disable=missing-function-docstring
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema
from src.test.examples.api.session_04_httpbin import HttpbinSession

pytestmark = mark.examples


class TestApiLevelFour:
    def test_get(self):
        schema = read_schema('get.json')

        with HttpbinSession() as session:
            response = session.get('/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        schema = read_schema('patch.json')

        with HttpbinSession() as session:
            response = session.patch('/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Type session. in your editor and look for put.
# Try the optional exercise in the README to add a second API client.
#
# How many times are you going to create a session by hand?
