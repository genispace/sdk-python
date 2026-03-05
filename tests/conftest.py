"""Pytest fixtures: shared client and mocks."""
import pytest


@pytest.fixture
def api_key():
    return "test-api-key-here"


@pytest.fixture
def base_url():
    return "https://api.genispace.ai"


@pytest.fixture
def config(api_key, base_url):
    return {"api_key": api_key, "base_url": base_url}
