"""Remember how we added the base URL to both get and patch?
Let's do the same thing with attach_response.

Call it once in AllureHttpbinSession.request. Now open the report
and compare the attachments with the ones you had at level 8.
"""
# pylint: disable=missing-function-docstring
import allure
import jsonschema
from pytest import mark

from src.test.api_helpers import load_json_resource

pytestmark = mark.examples


class TestApiLevelNine:
    @allure.title('GET /get')
    def test_get(self, allure_httpbin_session):
        schema = load_json_resource('get.json')

        response = allure_httpbin_session.get('/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH /patch')
    def test_patch(self, allure_httpbin_session):
        schema = load_json_resource('patch.json')

        response = allure_httpbin_session.patch('/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# In test_get replace '/get' with 'https://' and run just that test.
# Check the attachments. The schema is still there. With no host in the URL,
# the request fails before we get to attach_response. Put '/get' back.
#
# Have a look at ApiSession in src/main/session.py.
# Would you copy our request method there too?
