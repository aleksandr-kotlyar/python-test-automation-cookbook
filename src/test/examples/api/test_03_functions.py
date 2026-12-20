"""Write two functions, get and patch, and let them add the base URL.
And while we're at it, let's move all that file reading into read_schema.

Now have a look at test_patch. Just patch('/patch'). Beautiful, isn't it?
"""
# pylint: disable=missing-function-docstring
import jsonschema
import requests
from pytest import mark

from src.test.examples.api.schema import read_schema

pytestmark = mark.examples
BASE_URL = 'https://httpbin.org'


def get(url):
    return requests.get(f'{BASE_URL}{url}')


def patch(url):
    return requests.patch(f'{BASE_URL}{url}')


class TestApiLevelThree:
    def test_get(self):
        schema = read_schema('get.json')

        response = get('/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        schema = read_schema('patch.json')

        response = patch('/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Are you going to write a function for PUT, DELETE, HEAD and OPTIONS too?
#
# Try replacing get and patch with one request(method, path) function.
# Add BASE_URL to the path and call requests.request inside it.
# Change both tests and run them.
#
# Compare autocomplete for patch('/patch') and request('PATCH', '/patch').
