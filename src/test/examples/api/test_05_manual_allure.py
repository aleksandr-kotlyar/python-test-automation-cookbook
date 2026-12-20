# pylint: disable=missing-function-docstring
import json

import allure
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema

pytestmark = mark.examples


class TestApiLevelFive:
    """You have a few tests now. How do you like reading the results in the console?

    Let's add a human-readable report with Allure.
    Use allure.title to tell us a little more about the test.
    And what would you like to have at hand if the test failed?
    The URL you requested? The response you got? The schema you validated it against?

    Use allure.attach to put all three right there in the report."""

    @allure.title('GET "https://httpbin.org/get"')
    def test_get(self, httpbin_session):
        schema = read_schema('get.json')
        allure.attach(json.dumps(schema, indent=2), 'JSON schema', allure.attachment_type.JSON)

        response = httpbin_session.get('/get', timeout=30)
        allure.attach(response.request.url, 'Requested API', allure.attachment_type.URI_LIST)
        allure.attach(response.text, 'Response', allure.attachment_type.JSON)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH "https://httpbin.org/patch"')
    def test_patch(self, httpbin_session):
        schema = read_schema('patch.json')
        allure.attach(json.dumps(schema, indent=2), 'JSON schema', allure.attachment_type.JSON)

        response = httpbin_session.patch('/patch', timeout=30)
        allure.attach(response.request.url, 'Requested API', allure.attachment_type.URI_LIST)
        allure.attach(response.text, 'Response', allure.attachment_type.JSON)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
