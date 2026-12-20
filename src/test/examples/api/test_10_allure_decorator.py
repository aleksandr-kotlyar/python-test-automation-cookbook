"""Let's wrap the request method in a function.

    from functools import wraps
    from src.test.examples.api.allure_08_helpers import attach_response

    def log_response(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            response = function(*args, **kwargs)
            attach_response(response)
            return response

        return wrapper

Open session_10_decorated_httpbin.py. Copy the imports and log_response
above the class. Remove @allure_request_logger. Inside the class,
just below the request method, add this line.

    request = log_response(request)

Now request points to wrapper. It passes *args and **kwargs on to the
original method, attaches the response and returns it to the test.

Remove the assignment and put @log_response above def request.
Same thing. You've already used decorators with @pytest.fixture and @allure.title.

Try this below the class, without indentation.

    print(DecoratedHttpbinSession.request.__name__)

Run with -s to see the output. Remove @wraps(function) and run it again.

    pytest -s -m examples src/test/examples/api/test_10_allure_decorator.py

Got "wrapper" instead of "request"? @wraps copies the name and docstring
of the original method. Undo your changes and compare ApiSession and
DecoratedHttpbinSession. Both use @allure_request_logger.
"""
# pylint: disable=missing-function-docstring
import allure
import jsonschema
from pytest import mark

from src.test.api_helpers import load_json_resource

pytestmark = mark.examples


class TestApiLevelTen:
    @allure.title('GET /get')
    def test_get(self, decorated_httpbin_session):
        schema = load_json_resource('get.json')

        response = decorated_httpbin_session.get('/get')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)

    @allure.title('PATCH /patch')
    def test_patch(self, decorated_httpbin_session):
        schema = load_json_resource('patch.json')

        response = decorated_httpbin_session.patch('/patch')

        assert response.status_code == 200
        jsonschema.validate(response.json(), schema)


# Run the tests again. Open the request attachment and try the curl command.
# Remember the missing host at level 9. If the call raises an exception,
# the decorator never gets a response to attach.
#
# Now compare these two tests with the first two.
# How much code have we changed? And how many new things are we testing?
#
# Time to write the third test yourself. See the POST exercise in the README.
