# pylint: disable=missing-function-docstring
import json

import jsonschema
import requests
from pytest import mark

from src.test.examples.api.schema import RESOURCES_DIR

pytestmark = mark.examples
BASE_URL = 'https://httpbin.org'


class TestApiLevelTwo:
    """The same domain in every URL.

    I know you've already thought about extracting it somehow.
    What a pain it is to copy and paste it, type it or even see it
    over and over again in every single test.

    And what if somebody changes it in a few places and forgets the rest?
    How much time will you spend finding and fixing them all?

    But first, take a look at what you already have and try to improve it.
    Extract the base URL into a constant. Let's call it BASE_URL."""

    def test_get(self):
        with open(RESOURCES_DIR / 'get.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.get(f'{BASE_URL}/get', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        with open(RESOURCES_DIR / 'patch.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.patch(f'{BASE_URL}/patch', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
