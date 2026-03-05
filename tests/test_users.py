"""Tests for Users resource."""
import pytest
from unittest.mock import Mock, patch

from genispace import GeniSpace
from genispace.resources.users import Users
from genispace.types import GeniSpaceError


@pytest.fixture
def client(config):
    return GeniSpace(config)


@pytest.fixture
def users_client(config):
    return Users(config)


def test_get_profile(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "u1", "email": "u@example.com", "name": "User"}
        })
        out = users_client.get_profile()
    assert out["id"] == "u1"
    assert out["email"] == "u@example.com"


def test_get_profile_direct_data(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "id": "u1", "email": "u@example.com", "name": "User"
        })
        out = users_client.get_profile()
    assert out["id"] == "u1"


def test_update_profile(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "u1", "name": "New Name"}
        })
        out = users_client.update_profile({"name": "New Name"})
    assert out["name"] == "New Name"


def test_update_password(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"message": "ok"}
        })
        out = users_client.update_password({
            "currentPassword": "old",
            "newPassword": "new"
        })
    assert "message" in out or out.get("message") == "ok"


def test_get_settings(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"teamId": "t1", "preferences": {"theme": "dark"}}
        })
        out = users_client.get_settings()
    assert "teamId" in out or "preferences" in out


def test_get_teams(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": [{"id": "t1", "name": "Team", "role": "admin"}]
        })
        out = users_client.get_teams()
    assert isinstance(out, list)
    assert len(out) == 1
    assert out[0]["id"] == "t1"


def test_get_statistics(users_client):
    with patch.object(users_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"tasksCreated": 10, "successRate": 0.95}
        })
        out = users_client.get_statistics()
    assert "tasksCreated" in out or "successRate" in out


def test_client_has_users(client):
    assert client.users is not None
    assert isinstance(client.users, Users)
