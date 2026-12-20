import pytest

from src.test.examples.api.session_03_httpbin import HttpbinSession


@pytest.fixture(scope='session')
def httpbin_session() -> HttpbinSession:
    """Provide an HTTP session for examples that use relative URLs."""
    with HttpbinSession() as session:
        yield session
