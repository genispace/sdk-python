"""Tests for ApiKeys resource."""
import pytest
from unittest.mock import Mock, patch

from genispace.resources.api_keys import ApiKeys


@pytest.fixture
def config():
    return {"api_key": "test-key", "base_url": "https://api.genispace.ai"}


@pytest.fixture
def api_keys_client(config):
    return ApiKeys(config)


def test_list(api_keys_client):
    with patch.object(api_keys_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": [{"id": "k1", "name": "Key1"}]
        })
        out = api_keys_client.list()
    assert isinstance(out, list)
    assert out[0]["id"] == "k1"


def test_create(api_keys_client):
    with patch.object(api_keys_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "k1", "name": "New", "key": "secret-xxx"}
        })
        out = api_keys_client.create({"name": "New", "application": "Test"})
    assert out["key"] == "secret-xxx"


def test_get_api_key(api_keys_client):
    with patch.object(api_keys_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "k1", "name": "Key1"}
        })
        out = api_keys_client.get_api_key("k1")
    assert out["id"] == "k1"


def test_update(api_keys_client):
    with patch.object(api_keys_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "k1", "name": "Updated"}
        })
        out = api_keys_client.update("k1", {"name": "Updated"})
    assert out["name"] == "Updated"


def test_revoke(api_keys_client):
    with patch.object(api_keys_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "k1", "isRevoked": True}
        })
        out = api_keys_client.revoke("k1")
    assert out["isRevoked"] is True


def test_validate(api_keys_client):
    with patch.object(api_keys_client._session, "post") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "valid": True,
            "keyInfo": {"owner": {"name": "User"}}
        })
        out = api_keys_client.validate("some-key")
    assert out.get("valid") is True


def test_list_team_keys(api_keys_client):
    with patch.object(api_keys_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": [{"id": "k1"}]
        })
        out = api_keys_client.list_team_keys("team1")
    assert isinstance(out, list)
