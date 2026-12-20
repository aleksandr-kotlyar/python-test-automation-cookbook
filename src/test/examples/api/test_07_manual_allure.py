"""Your test expected 201 and got 200. Now try to find the response body.

Give the test a title with allure.title. Use allure.attach to keep
the URL, response body and schema at hand when the test fails.
"""
# pylint: disable=missing-function-docstring
import json

import allure
import jsonschema
from pytest import mark

from src.test.examples.api.schema import read_schema

pytestmark = mark.examples


class TestApiLevelSeven:
    @allure.title('GET /get')
    def test_get(self, httpbin_session):
        schema = read_schema('get.json')
        allure.attach(json.dumps(schema, indent=2), 'JSON schema', allure.attachment_type.JSON)

        response = httpbin_session.get('/get')
        allure.attach(response.request.url, 'Requested API', allure.attachment_type.URI_LIST)
        allure.attach(response.text, 'Response', allure.attachment_type.JSON)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH /patch')
    def test_patch(self, httpbin_session):
        schema = read_schema('patch.json')
        allure.attach(json.dumps(schema, indent=2), 'JSON schema', allure.attachment_type.JSON)

        response = httpbin_session.patch('/patch')
        allure.attach(response.request.url, 'Requested API', allure.attachment_type.URI_LIST)
        allure.attach(response.text, 'Response', allure.attachment_type.JSON)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Expect 201 in test_get again. Compare the two Allure reports.
#
# Now count the calls to allure.attach you copied into test_patch.
# Which lines would you move out of the tests? Try it yourself first.
