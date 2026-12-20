# pylint: disable=arguments-differ
from requests import Response, Session


class BaseUrlSession(Session):
    """Resolve relative URLs against a configurable base URL."""

    def __init__(self, base_url: str, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = base_url.rstrip('/')

    def request(self, method, url, **kwargs) -> Response:
        full_url = url if url.startswith('http') else f'{self.base_url}/{url.lstrip("/")}'
        return super().request(method=method, url=full_url, **kwargs)


class HttpbinSession(BaseUrlSession):
    """Httpbin session with relative URLs."""

    def __init__(self):
        super().__init__(base_url='https://httpbin.org')
