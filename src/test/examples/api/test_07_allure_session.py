# pylint: disable=missing-function-docstring
import allure
import jsonschema
from pytest import mark

from src.test.api_helpers import load_json_resource

pytestmark = mark.examples


class TestApiLevelSeven:
    """What if you could have your patch method back and keep all the Allure attachments?

    Take a look at get and patch in requests.Session.
    See which method they both call? That's right, request.
    So how many methods do we have to decorate to log both requests?

    Have a look at AllureHttpbinSession. Now open the report and compare
    the request attachment with the one you had at the previous level.
    How about copying that curl command and trying it yourself?"""

    @allure.title('GET "https://httpbin.org/get"')
    def test_get(self, allure_httpbin_session):
        schema = load_json_resource('get.json')

        response = allure_httpbin_session.get('/get', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH "https://httpbin.org/patch"')
    def test_patch(self, allure_httpbin_session):
        schema = load_json_resource('patch.json')

        response = allure_httpbin_session.patch('/patch', timeout=30)

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
