# pylint: disable=missing-function-docstring
import allure
import jsonschema
from pytest import mark

from src.test.api_helpers import load_json_resource

pytestmark = mark.examples


class TestApiLevelSix:
    """You have two tests doing much the same thing and quite a lot of duplicated Allure code.

    There are several ways to extract the common parts. Try it yourself first.
    Which lines would you move out of the tests?

    Let's read the schema and attach it in load_json_resource.
    And let's send the request and attach the URL and the response in one method.

    Something like this... That solves the problem, doesn't it?
    By the way, what happened to our patch method and autocomplete?"""

    @staticmethod
    def request(session, method, path):
        response = session.request(method, path, timeout=30)
        allure.attach(response.request.url, 'Requested API', allure.attachment_type.URI_LIST)
        allure.attach(response.text, 'Response', allure.attachment_type.JSON)
        return response

    @allure.title('GET "https://httpbin.org/get"')
    def test_get(self, httpbin_session):
        schema = load_json_resource('get.json')

        response = self.request(httpbin_session, 'GET', '/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH "https://httpbin.org/patch"')
    def test_patch(self, httpbin_session):
        schema = load_json_resource('patch.json')

        response = self.request(httpbin_session, 'PATCH', '/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)
