from requests import Response

from src.main.allure_helpers import allure_request_logger
from src.test.examples.api.session_03_httpbin import HttpbinSession


class AllureHttpbinSession(HttpbinSession):
    """Httpbin session that attaches requests and responses to Allure."""

    @allure_request_logger
    def request(self, method, url, **kwargs) -> Response:
        return super().request(method, url, **kwargs)
