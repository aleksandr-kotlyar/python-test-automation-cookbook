from src.main.allure_helpers import allure_request_logger
from src.test.examples.api.session_04_httpbin import HttpbinSession


class DecoratedHttpbinSession(HttpbinSession):
    """Log requests and responses with the same decorator as ApiSession."""

    @allure_request_logger
    def request(self, method, url, **kwargs):
        return super().request(method, url, **kwargs)
