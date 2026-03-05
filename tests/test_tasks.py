"""Tests for Tasks resource."""
import pytest
from unittest.mock import Mock, patch

from genispace.resources.tasks import Tasks


@pytest.fixture
def config():
    return {"api_key": "test-key", "base_url": "https://api.genispace.ai"}


@pytest.fixture
def tasks_client(config):
    return Tasks(config)


def test_list(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"data": [{"id": "t1", "name": "Task"}], "pagination": {"page": 1, "total": 1}}
        })
        out = tasks_client.list()
    assert "data" in out
    assert isinstance(out["data"], list)
    assert out["data"][0]["id"] == "t1"


def test_list_params(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "data": [],
            "pagination": {}
        })
        tasks_client.list({"status": "COMPLETED", "page": 1})
    call_kw = req.call_args[1]
    assert call_kw.get("params", {}).get("status") == "COMPLETED"


def test_get_task(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "t1", "name": "Task", "type": "SCHEDULED"}
        })
        out = tasks_client.get_task("t1")
    assert out["id"] == "t1"


def test_execute(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"executionId": "e1", "status": "RUNNING"}
        })
        out = tasks_client.execute("t1", {"param": "value"})
    assert out is not None


def test_get_execution(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "e1", "taskId": "t1", "status": "COMPLETED"}
        })
        out = tasks_client.get_execution("e1")
    assert out["id"] == "e1"


def test_get_schema(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "t1", "inputs": {"x": {"type": "string"}}}
        })
        out = tasks_client.get_schema("t1")
    assert "inputs" in out


def test_get_run_status(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "e1", "status": "RUNNING", "logs": []}
        })
        out = tasks_client.get_run_status("e1")
    assert out["status"] == "RUNNING"


def test_cancel_execution(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {"success": True})
        tasks_client.cancel_execution("e1")
    req.assert_called_once()


def test_get_task_stats(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"totalRuns": 10, "successRate": "0.95"}
        })
        out = tasks_client.get_task_stats("t1")
    assert "totalRuns" in out or "successRate" in out


def test_get_executions(tasks_client):
    with patch.object(tasks_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"data": [{"id": "e1"}], "pagination": {}}
        })
        out = tasks_client.get_executions()
    assert "data" in out
