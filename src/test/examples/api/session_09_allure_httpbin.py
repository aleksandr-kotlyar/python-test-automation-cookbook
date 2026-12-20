from src.test.examples.api.allure_08_helpers import attach_response
from src.test.examples.api.session_04_httpbin import HttpbinSession


class AllureHttpbinSession(HttpbinSession):
    """Httpbin session that attaches requests and responses to Allure."""

    def request(self, method, url, **kwargs):
        response = super().request(method, url, **kwargs)
        attach_response(response)
        return response
