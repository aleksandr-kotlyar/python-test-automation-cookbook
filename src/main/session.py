# pylint: disable=arguments-differ
from requests import Session, Response

from src.main.allure_helpers import allure_request_logger


class ApiSession(Session):
    """Requests api session which Log request/response to allure attachments and console."""

    @allure_request_logger
    def request(self, method, url, **kwargs) -> Response:
        response = super().request(method=method, url=url, **kwargs)
        return response
