"""
GeniSpace Python SDK - Official client for GeniSpace AI Platform.
Mirrors sdk-javascript API surface.
"""
from typing import Any, Dict, Optional  # noqa: F401

from .client.base import BaseClient
from .resources.users import Users
from .resources.api_keys import ApiKeys
from .resources.agents import Agents
from .resources.tasks import Tasks
from .resources.storage import Storage
from .types import GeniSpaceError

__version__ = "1.0.0"


class GeniSpace:
    """GeniSpace SDK 主客户端。支持 config 字典或 api_key=/base_url= 关键字参数。"""

    def __init__(self, config: Optional[Dict[str, Any]] = None, **kwargs: Any):
        self._config = dict(config or {}, **kwargs)
        self.users = Users(self._config)
        self.api_keys = ApiKeys(self._config)
        self.agents = Agents(self._config)
        self.tasks = Tasks(self._config)
        self.storage = Storage(self._config)

    def update_api_key(self, api_key: str) -> None:
        self._config["apiKey"] = api_key
        self._config["api_key"] = api_key
        for attr in (self.users, self.api_keys, self.agents, self.tasks, self.storage):
            attr.update_api_key(api_key)

    def update_base_url(self, base_url: str) -> None:
        self._config["baseURL"] = base_url
        self._config["base_url"] = base_url
        for attr in (self.users, self.api_keys, self.agents, self.tasks, self.storage):
            attr.update_base_url(base_url)

    def get_config(self) -> Dict[str, Any]:
        return dict(self._config)


__all__ = [
    "GeniSpace",
    "GeniSpaceError",
    "Users",
    "ApiKeys",
    "Agents",
    "Tasks",
    "Storage",
]
