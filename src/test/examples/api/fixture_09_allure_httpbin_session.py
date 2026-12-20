import pytest

from src.test.examples.api.session_09_allure_httpbin import AllureHttpbinSession


@pytest.fixture
def allure_httpbin_session():
    """Provide an HTTP session that adds request and response attachments."""
    with AllureHttpbinSession() as session:
        yield session
