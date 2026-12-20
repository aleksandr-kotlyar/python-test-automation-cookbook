# pylint: disable=missing-function-docstring
import json

import jsonschema
import requests
from pytest import mark

from src.test.examples.api.schema import RESOURCES_DIR

pytestmark = mark.examples


class TestApiLevelOne:
    """The start of the project. Your first two API tests.

    One for a GET request and one for a PATCH request.
    Check that the server returns 200 and use jsonschema to validate
    the response body against the JSON schema.

    Have you noticed the empty lines in each test?
    That's how we separate the three parts of the AAA pattern
    (Arrange, Act, Assert)."""

    def test_get(self):
        with open(RESOURCES_DIR / 'get.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.get('https://httpbin.org/get', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        with open(RESOURCES_DIR / 'patch.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.patch('https://httpbin.org/patch', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
