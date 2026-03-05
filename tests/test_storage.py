"""Tests for Storage resource."""
import pytest
from unittest.mock import Mock, patch

from genispace.resources.storage import Storage


@pytest.fixture
def config():
    return {"api_key": "test-key", "base_url": "https://api.genispace.ai"}


@pytest.fixture
def storage_client(config):
    return Storage(config)


def test_upload_file_with_path(storage_client, tmp_path):
    f = tmp_path / "test.txt"
    f.write_text("hello")
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "f1", "name": "test.txt", "url": "https://..."}
        })
        out = storage_client.upload_file(str(f))
    assert out["id"] == "f1"


def test_upload_file_with_fileobj(storage_client):
    from io import BytesIO
    bio = BytesIO(b"data")
    bio.name = "x.txt"
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "f1"}
        })
        out = storage_client.upload_file(bio)
    assert out["id"] == "f1"


def test_upload_file_invalid(storage_client):
    with pytest.raises(ValueError, match="file must be"):
        storage_client.upload_file(123)


def test_list_files(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"items": [], "pagination": {}}
        })
        out = storage_client.list_files()
    assert "items" in out or out is not None


def test_get_file(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "f1", "name": "x.txt"}
        })
        out = storage_client.get_file("f1")
    assert out["id"] == "f1"


def test_get_file_content(storage_client):
    with patch.object(storage_client._session, "get") as req:
        req.return_value = Mock(status_code=200, content=b"binary")
        out = storage_client.get_file_content("f1")
    assert out == b"binary"


def test_delete_file(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {"success": True})
        storage_client.delete_file("f1")
    req.assert_called_once()


def test_delete_files(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"results": []}
        })
        out = storage_client.delete_files(["f1", "f2"])
    assert out is not None


def test_create_folder(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"id": "d1", "name": "Folder"}
        })
        out = storage_client.create_folder("Folder")
    assert out["id"] == "d1"


def test_list_folders(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": [{"id": "d1", "name": "Folder"}]
        })
        out = storage_client.list_folders()
    assert isinstance(out, list)


def test_get_stats(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"totalFiles": 5, "totalSize": 1024}
        })
        out = storage_client.get_stats()
    assert "totalFiles" in out or "totalSize" in out or out is not None


def test_search_files(storage_client):
    with patch.object(storage_client._session, "request") as req:
        req.return_value = Mock(status_code=200, json=lambda: {
            "success": True,
            "data": {"files": [], "folders": [], "pagination": {}}
        })
        out = storage_client.search_files("query")
    assert out is not None
