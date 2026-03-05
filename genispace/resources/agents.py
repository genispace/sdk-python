"""
智能体管理资源 - Mirrors sdk-javascript/src/resources/agents.ts
"""
from typing import Any, Dict, List, Optional

from ..client.base import BaseClient


class Agents(BaseClient):
    """智能体管理资源"""

    def list(
        self,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取智能体列表"""
        r = self.get("/agents", params=params or {})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """创建智能体"""
        r = self.post("/agents", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_agent(self, agent_id: str) -> Dict[str, Any]:
        """获取智能体详情"""
        r = self.get(f"/agents/{agent_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def delete_agent(self, agent_id: str) -> None:
        """删除智能体"""
        self.delete(f"/agents/{agent_id}")

    def execute(self, agent_id: str, data: Dict[str, Any]) -> Any:
        """智能体任务执行"""
        r = self.post(f"/agents/{agent_id}/execute", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def chat(self, agent_id: str, data: Dict[str, Any]) -> Any:
        """智能体聊天对话"""
        r = self.post(f"/agents/{agent_id}/chat", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_mcp_tools(self, agent_id: str) -> Dict[str, Any]:
        """获取智能体绑定的 MCP 工具列表"""
        r = self.get(f"/agents/{agent_id}/mcp/tools")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def create_session(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """创建智能体会话"""
        r = self.post("/agents/sessions", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_sessions(
        self,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取用户的智能体会话列表"""
        r = self.get("/agents/sessions", params=params or {})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_session(self, session_id: str) -> Dict[str, Any]:
        """获取会话详情"""
        r = self.get(f"/agents/sessions/{session_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def update_session(self, session_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """更新会话信息"""
        r = self.patch(f"/agents/sessions/{session_id}", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def delete_session(self, session_id: str) -> None:
        """删除会话"""
        self.delete(f"/agents/sessions/{session_id}")

    def get_session_messages(
        self,
        session_id: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取会话消息列表"""
        r = self.get(f"/agents/sessions/{session_id}/messages", params=params or {})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def delete_session_messages(self, session_id: str) -> Dict[str, Any]:
        """删除会话中的所有消息"""
        r = self.delete(f"/agents/sessions/{session_id}/messages")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_memory(
        self,
        agent_id: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取智能体记忆列表"""
        r = self.get(f"/agents/{agent_id}/memory", params=params or {})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def create_memory(self, agent_id: str, data: Dict[str, Any]) -> Any:
        """手动创建记忆"""
        r = self.post(f"/agents/{agent_id}/memory", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def update_memory(
        self,
        agent_id: str,
        memory_id: str,
        data: Dict[str, Any],
    ) -> Any:
        """更新记忆"""
        r = self.put(f"/agents/{agent_id}/memory/{memory_id}", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def delete_memory(self, agent_id: str, memory_id: str) -> None:
        """删除记忆"""
        self.delete(f"/agents/{agent_id}/memory/{memory_id}")

    def search_memory(self, agent_id: str, data: Dict[str, Any]) -> Any:
        """搜索记忆"""
        r = self.post(f"/agents/{agent_id}/memory/search", data)
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def clear_session_memory(
        self,
        agent_id: str,
        session_id: str,
        data: Optional[Dict[str, Any]] = None,
    ) -> None:
        """清除会话记忆"""
        self.delete(
            f"/agents/{agent_id}/memory/session/{session_id}",
            params=data,
        )

    def clear_memory(
        self,
        agent_id: str,
        data: Optional[Dict[str, Any]] = None,
    ) -> None:
        """清除智能体记忆"""
        self.delete(
            f"/agents/{agent_id}/memory/clear",
            params=data,
        )
