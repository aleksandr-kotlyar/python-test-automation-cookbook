"""The same domain in every URL.

What a pain to copy and paste it, type it or even see it over and over again.
Let's put it in a constant and call it BASE_URL.
"""
# pylint: disable=missing-function-docstring
import json

import jsonschema
import requests
from pytest import mark

from src.test.examples.api.schema import RESOURCES_DIR

pytestmark = mark.examples
BASE_URL = 'https://httpbin.org'


class TestApiLevelTwo:
    """Same two tests, same two requests.

    Now how many lines do you have to change
    if somebody changes the domain?
    """

    def test_get(self):
        with open(RESOURCES_DIR / 'get.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.get(f'{BASE_URL}/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    def test_patch(self):
        with open(RESOURCES_DIR / 'patch.json', encoding='utf-8') as resource_file:
            schema = json.load(resource_file)

        response = requests.patch(f'{BASE_URL}/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Have a look at test_patch. You still have to put the URL together.
# What if you could simply write patch('/patch')?
