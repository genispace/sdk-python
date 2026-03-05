"""
API Key 管理资源 - Mirrors sdk-javascript/src/resources/apiKeys.ts
"""
from typing import Any, Dict, List, Optional

from ..client.base import BaseClient


class ApiKeys(BaseClient):
    """API Key 管理资源"""

    def list(self) -> List[Dict[str, Any]]:
        """获取用户的所有 API 密钥"""
        r = self.get("/api-keys")
        data = r.get("data") if isinstance(r, dict) and "data" in r else r
        return data if isinstance(data, list) else []

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """创建新的 API 密钥"""
        r = self.post("/api-keys", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_api_key(self, key_id: str) -> Dict[str, Any]:
        """获取单个 API 密钥详情"""
        r = self.get(f"/api-keys/{key_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def update(self, key_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """更新 API 密钥信息"""
        r = self.put(f"/api-keys/{key_id}", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def revoke(self, key_id: str) -> Dict[str, Any]:
        """撤销 API 密钥"""
        r = self.post(f"/api-keys/{key_id}/revoke")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def list_team_keys(self, team_id: str) -> List[Dict[str, Any]]:
        """获取团队的所有 API 密钥"""
        r = self.get(f"/api-keys/teams/{team_id}")
        data = r.get("data") if isinstance(r, dict) and "data" in r else r
        return data if isinstance(data, list) else []

    def list_member_keys(self, team_id: str, member_id: str) -> List[Dict[str, Any]]:
        """获取团队成员的 API 密钥"""
        r = self.get(f"/api-keys/teams/{team_id}/members/{member_id}")
        data = r.get("data") if isinstance(r, dict) and "data" in r else r
        return data if isinstance(data, list) else []

    def revoke_member_key(
        self, team_id: str, member_id: str, key_id: str
    ) -> Dict[str, Any]:
        """团队管理员撤销成员的 API 密钥"""
        r = self.post(
            f"/api-keys/teams/{team_id}/members/{member_id}/{key_id}/revoke"
        )
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def validate(self, api_key: str) -> Dict[str, Any]:
        """验证 API 密钥有效性（无认证请求）"""
        return self.post_without_auth("/validate/api-key", {"apiKey": api_key})
