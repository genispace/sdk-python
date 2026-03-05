"""Tests for Agents resource."""
import pytest
from unittest.mock import Mock, patch

from genispace.resources.agents import Agents


@pytest.fixture
def config():
    return {"api_key": "test-key", "base_url": "https://api.genispace.ai"}


@pytest.fixture
def agents_client(config):
    return Agents(config)


def test_list(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"data": [{"id": "a1", "name": "Agent"}], "pagination": {}}
        })
        out = agents_client.list()
    assert "data" in out or (isinstance(out, dict) and ("data" in out or "pagination" in out))


def test_list_direct(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "data": [{"id": "a1"}],
            "pagination": {"page": 1, "total": 1}
        })
        out = agents_client.list()
    assert out is not None


def test_create(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "a1", "name": "Bot", "agentType": "CHAT"}
        })
        out = agents_client.create({
            "name": "Bot",
            "model": "gpt-4",
            "systemPrompt": "You are helpful."
        })
    assert out["id"] == "a1"


def test_get_agent(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "a1", "name": "Bot"}
        })
        out = agents_client.get_agent("a1")
    assert out["id"] == "a1"


def test_delete_agent(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {"success": True})
        agents_client.delete_agent("a1")
    req.assert_called_once()


def test_execute(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"output": "result"}
        })
        out = agents_client.execute("a1", {"inputs": {"query": "hi"}})
    assert out is not None


def test_chat(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"contents": []}
        })
        out = agents_client.chat("a1", {"contents": [{"type": "text", "text": "Hi"}]})
    assert out is not None


def test_create_session(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"sessionId": "s1", "agentId": "a1"}
        })
        out = agents_client.create_session({"title": "Chat", "sessionType": "chat"})
    assert out.get("sessionId") == "s1"


def test_get_sessions(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"data": [], "pagination": {}}
        })
        out = agents_client.get_sessions()
    assert out is not None


def test_get_memory(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"data": [], "pagination": {}}
        })
        out = agents_client.get_memory("a1")
    assert out is not None


def test_search_memory(agents_client):
    with patch.object(agents_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"results": []}
        })
        out = agents_client.search_memory("a1", {"query": "test"})
    assert out is not None
