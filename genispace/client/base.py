"""
GeniSpace API 基础客户端
Mirrors sdk-javascript/src/client/base.ts
"""
import time
from typing import Any, Dict, Optional, Union

import requests

from ..types import GeniSpaceConfig, GeniSpaceError


def _normalize_config(config: Dict[str, Any]) -> Dict[str, Any]:
    """Support both api_key/base_url (Python) and apiKey/baseURL (JS-style)."""
    out = {
        "baseURL": "https://api.genispace.ai",
        "timeout": 30000,
        "retries": 3,
        "retryDelay": 1000,
    }
    key_map = {"api_key": "apiKey", "base_url": "baseURL", "retry_delay": "retryDelay"}
    for k, v in config.items():
        if v is None:
            continue
        out[key_map.get(k, k)] = v
    return out


class BaseClient:
    """GeniSpace API 基础 HTTP 客户端，支持重试与统一错误处理"""

    def __init__(self, config: GeniSpaceConfig):
        self.config = _normalize_config(dict(config))
        self._session = requests.Session()
        self._session.headers.update(
            {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.config.get('apiKey') or ''}",
                "User-Agent": "GeniSpace-SDK-Python/1.0.0",
            }
        )
        self._session.timeout = self.config.get("timeout", 30)

    def _url(self, path: str) -> str:
        base = (self.config.get("baseURL") or "https://api.genispace.ai").rstrip("/")
        return f"{base}{path}"

    def _handle_response(self, response: requests.Response) -> Any:
        try:
            data = response.json()
        except Exception:
            data = {}
        has_success = "success" in data
        if has_success and not data.get("success"):
            raise GeniSpaceError(
                data.get("error", "请求失败"),
                code=data.get("code"),
                status_code=response.status_code,
            )
        if has_success:
            return {
                "success": data.get("success"),
                "data": data.get("data"),
                "error": data.get("error"),
                "code": data.get("code"),
                "message": data.get("message"),
                "timestamp": data.get("timestamp"),
            }
        return data

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        files: Optional[Dict[str, Any]] = None,
        **kwargs: Any,
    ) -> Any:
        url = self._url(path)
        retries = int(self.config.get("retries") or 0)
        retry_delay = int(self.config.get("retryDelay") or 1000) / 1000.0
        last_error = None
        for attempt in range(retries + 1):
            try:
                resp = self._session.request(
                    method,
                    url,
                    params=params,
                    json=json,
                    data=data,
                    files=files,
                    timeout=kwargs.get("timeout", self.config.get("timeout", 30) / 1000.0),
                    **{k: v for k, v in kwargs.items() if k != "timeout"},
                )
                if resp.status_code >= 400:
                    try:
                        err_data = resp.json()
                    except Exception:
                        err_data = {}
                    raise GeniSpaceError(
                        err_data.get("error", err_data.get("message", resp.text or "请求失败")),
                        code=err_data.get("code", f"HTTP_{resp.status_code}"),
                        status_code=resp.status_code,
                    )
                return self._handle_response(resp)
            except GeniSpaceError:
                raise
            except requests.RequestException as e:
                last_error = e
                if attempt < retries:
                    time.sleep(retry_delay)
                else:
                    raise GeniSpaceError(
                        str(getattr(e, "message", e)) or "网络请求失败",
                        code="NETWORK_ERROR",
                    ) from e
        if last_error:
            raise last_error
        raise GeniSpaceError("请求失败", code="UNKNOWN_ERROR")

    def get(self, path: str, params: Optional[Dict[str, Any]] = None, **kwargs: Any) -> Any:
        return self._request("GET", path, params=params, **kwargs)

    def post(
        self,
        path: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        files: Optional[Dict[str, Any]] = None,
        **kwargs: Any,
    ) -> Any:
        if files:
            return self._request("POST", path, data=data, files=files, **kwargs)
        return self._request("POST", path, json=json or data, **kwargs)

    def put(self, path: str, data: Optional[Dict[str, Any]] = None, **kwargs: Any) -> Any:
        return self._request("PUT", path, json=data, **kwargs)

    def patch(self, path: str, data: Optional[Dict[str, Any]] = None, **kwargs: Any) -> Any:
        return self._request("PATCH", path, json=data, **kwargs)

    def delete(self, path: str, params: Optional[Dict[str, Any]] = None, **kwargs: Any) -> Any:
        return self._request("DELETE", path, params=params, **kwargs)

    def post_without_auth(self, path: str, data: Optional[Dict[str, Any]] = None, **kwargs: Any) -> Any:
        """无认证 POST（如验证 API Key）"""
        url = self._url(path)
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "GeniSpace-SDK-Python/1.0.0",
        }
        resp = self._session.post(url, json=data, headers=headers, **kwargs)
        if path.find("/validate/") >= 0:
            try:
                return resp.json()
            except Exception:
                return {}
        if resp.status_code >= 400:
            try:
                err_data = resp.json()
            except Exception:
                err_data = {}
            raise GeniSpaceError(
                err_data.get("error", err_data.get("message", "请求失败")),
                code=err_data.get("code"),
                status_code=resp.status_code,
            )
        return self._handle_response(resp)

    def update_api_key(self, api_key: str) -> None:
        self.config["apiKey"] = api_key
        self._session.headers["Authorization"] = f"Bearer {api_key}"

    def update_base_url(self, base_url: str) -> None:
        self.config["baseURL"] = base_url
