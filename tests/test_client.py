"""Tests for main GeniSpace client and base client."""
import pytest
from unittest.mock import Mock, patch

from genispace import GeniSpace, GeniSpaceError
from genispace.client.base import BaseClient
from genispace.types import GeniSpaceConfig


def test_client_accepts_api_key_and_base_url():
    client = GeniSpace({"api_key": "k", "base_url": "https://custom.api"})
    assert client.users.config.get("apiKey") == "k"
    assert client.users.config.get("baseURL") == "https://custom.api"


def test_client_accepts_js_style_config():
    client = GeniSpace({"apiKey": "k2", "baseURL": "https://api.genispace.ai"})
    assert client.users.config.get("apiKey") == "k2"


def test_client_accepts_kwargs():
    client = GeniSpace(api_key="kw-key", base_url="https://kw.example.com")
    assert client.users.config.get("apiKey") == "kw-key"


def test_update_api_key():
    client = GeniSpace({"api_key": "k1"})
    client.update_api_key("k2")
    assert client.users.config.get("apiKey") == "k2"


def test_update_base_url():
    client = GeniSpace({"api_key": "k", "base_url": "https://a.com"})
    client.update_base_url("https://b.com")
    assert client.get_config()["baseURL"] == "https://b.com"


def test_get_config():
    client = GeniSpace({"api_key": "k", "base_url": "https://x.com"})
    cfg = client.get_config()
    assert "apiKey" in cfg or "api_key" in cfg
    assert cfg.get("baseURL") == "https://x.com" or cfg.get("base_url") == "https://x.com"


def test_genispace_error():
    err = GeniSpaceError("msg", code="ERR", status_code=400)
    assert str(err) != ""
    assert err.code == "ERR"
    assert err.status_code == 400


def test_base_client_raises_on_api_error():
    client = BaseClient({"api_key": "k", "base_url": "https://api.genispace.ai"})
    with patch.object(client._session, "request") as req:
        req.return_value = Mock(status_code=401, json=lambda: {
            "success": False,
            "error": "Unauthorized",
            "code": "UNAUTHORIZED"
        })
        with pytest.raises(GeniSpaceError) as exc_info:
            client.get("/users/me")
    assert exc_info.value.code == "UNAUTHORIZED"
