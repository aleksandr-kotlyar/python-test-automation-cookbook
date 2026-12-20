"""Where did we get new_httpbin_session from? We didn't even import it!

Follow the import in conftest.py to the fixture. Pytest finds it by
the argument name, calls it and passes the result to the test.
We still have to close the session ourselves.
"""
# pylint: disable=missing-function-docstring
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema

pytestmark = mark.examples


class TestApiLevelFive:
    def test_get(self, new_httpbin_session):
        schema = read_schema('get.json')

        with new_httpbin_session as session:
            response = session.get('/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self, new_httpbin_session):
        schema = read_schema('patch.json')

        with new_httpbin_session as session:
            response = session.patch('/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Put breakpoints on the return line in the fixture and in requests.Session.close.
# Run test_get. Change 'get.json' to 'no_such_file.json' and try again.
#
# The fixture has already created the session. We never got to "with".
# Who's going to close it now?
