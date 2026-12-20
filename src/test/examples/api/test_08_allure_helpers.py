"""Two tests doing much the same thing and quite a lot of duplicated Allure code.

Read the schema and attach it in load_json_resource.
Move the other two calls to allure.attach into attach_response.
"""
# pylint: disable=missing-function-docstring
import allure
import jsonschema
from pytest import mark

from src.test.api_helpers import load_json_resource
from src.test.examples.api.allure_08_helpers import attach_response

pytestmark = mark.examples


class TestApiLevelEight:
    @allure.title('GET /get')
    def test_get(self, httpbin_session):
        schema = load_json_resource('get.json')

        response = httpbin_session.get('/get')
        attach_response(response)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH /patch')
    def test_patch(self, httpbin_session):
        schema = load_json_resource('patch.json')

        response = httpbin_session.patch('/patch')
        attach_response(response)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Comment out attach_response(response) in test_patch.
# Run both tests and compare their attachments.
#
# Both tests passed. How would you spot a missing attachment
# in a report with a hundred tests?
