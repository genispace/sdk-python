"""
用户管理资源 - Mirrors sdk-javascript/src/resources/users.ts
"""
from typing import Any, Dict, List, Optional

from ..client.base import BaseClient
from ..types import User, UserPreferences, UpdatePasswordRequest


class Users(BaseClient):
    """用户管理资源"""

    def get_profile(self) -> Dict[str, Any]:
        """获取当前用户资料"""
        r = self.get("/users/me")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def update_profile(
        self,
        data: Dict[str, Any],
    ) -> Dict[str, Any]:
        """更新当前用户资料"""
        r = self.put("/users/me", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def update_password(self, data: UpdatePasswordRequest) -> Dict[str, Any]:
        """修改密码"""
        return self.put("/users/me/password", data)

    def get_settings(self) -> Dict[str, Any]:
        """获取用户完整设置（teamId + preferences）"""
        r = self.get("/users/me/settings")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def update_settings(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """更新用户完整设置"""
        r = self.put("/users/me/settings", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def bind_phone(self, phone_number: str) -> Dict[str, Any]:
        """绑定手机号"""
        return self.post("/users/me/bind-phone", {"phoneNumber": phone_number})

    def get_teams(self) -> List[Dict[str, Any]]:
        """获取用户的团队列表"""
        r = self.get("/users/teams")
        data = r.get("data") if isinstance(r, dict) and "data" in r else r
        return data if isinstance(data, list) else []

    def get_statistics(self) -> Dict[str, Any]:
        """获取用户统计信息"""
        r = self.get("/users/statistics")
        return r.get("data") if isinstance(r, dict) and "data" in r else r
