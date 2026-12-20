import pytest

from src.test.examples.api.session_04_httpbin import HttpbinSession


@pytest.fixture
def httpbin_session():
    """Open a session for each test and close it afterwards."""
    with HttpbinSession() as session:
        yield session
