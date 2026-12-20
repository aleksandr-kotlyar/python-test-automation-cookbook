import pytest

from src.test.examples.api.session_10_decorated_httpbin import DecoratedHttpbinSession


@pytest.fixture
def decorated_httpbin_session():
    """Provide a session with the shared Allure logging decorator."""
    with DecoratedHttpbinSession() as session:
        yield session
