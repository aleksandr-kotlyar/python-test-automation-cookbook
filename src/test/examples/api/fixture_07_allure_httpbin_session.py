import pytest

from src.test.examples.api.session_07_allure_httpbin import AllureHttpbinSession


@pytest.fixture(scope='session')
def allure_httpbin_session() -> AllureHttpbinSession:
    """Provide an HTTP session that adds request and response attachments."""
    with AllureHttpbinSession() as session:
        yield session
