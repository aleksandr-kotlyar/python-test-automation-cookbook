import json
from pathlib import Path

RESOURCES_DIR = Path(__file__).resolve().parents[2] / 'resources'


def read_schema(filename):
    """Read a JSON schema without adding an Allure attachment."""
    with open(RESOURCES_DIR / filename, encoding='utf-8') as resource_file:
        return json.load(resource_file)
