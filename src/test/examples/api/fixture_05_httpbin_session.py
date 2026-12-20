import pytest

from src.test.examples.api.session_04_httpbin import HttpbinSession


@pytest.fixture
def new_httpbin_session():
    """Return a new session for each test. The test closes it."""
    return HttpbinSession()
