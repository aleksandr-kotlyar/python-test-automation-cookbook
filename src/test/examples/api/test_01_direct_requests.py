"""Open https://httpbin.org/get in your browser. Find the URL you just typed.
Compare the response with src/test/resources/get.json. That's our schema.
It describes what we expect to get back.
"""
# pylint: disable=missing-function-docstring
import json

import jsonschema
import requests
from pytest import mark

from src.test.examples.api.schema import RESOURCES_DIR

pytestmark = mark.examples


class TestApiLevelOne:
    """Your first two API tests.

    One for a GET request and one for a PATCH request.
    Check that the server returns 200 and use jsonschema to validate
    the response body against the JSON schema.

    Two checks and only one assert?
    What happens if the response doesn't match the schema?

    Have you noticed the empty lines in each test?
    That's how we separate the three parts of the AAA pattern
    (Arrange, Act, Assert).
    """

    def test_get(self):
        with open(RESOURCES_DIR / 'get.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.get('https://httpbin.org/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        with open(RESOURCES_DIR / 'patch.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.patch('https://httpbin.org/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Now imagine you have a hundred tests and somebody changes the domain.
# How many URLs are you going to edit?
