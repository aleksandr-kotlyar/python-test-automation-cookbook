import allure


def attach_response(response):
    """Attach the requested URL and the response body to the Allure report."""
    allure.attach(response.request.url, 'Requested API', allure.attachment_type.URI_LIST)
    allure.attach(response.text, 'Response', allure.attachment_type.JSON)
