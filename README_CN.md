# GeniSpace Python SDK

> Official Python SDK for GeniSpace AI Platform (API 与 [sdk-javascript](https://github.com/genispace/sdk-javascript) 对齐)

[![PyPI version](https://badge.fury.io/py/genispace.svg)](https://pypi.org/project/genispace/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## 🎯 Overview

GeniSpace Python SDK 是 [GeniSpace.ai](https://genispace.ai) 的官方 Python 客户端，提供用户管理、智能体控制、任务执行、存储等完整 API 能力，与 JavaScript/TypeScript SDK 接口一致。

### Key Features

- 🔐 **API Key 认证** - 安全 API Key 管理与鉴权
- 👤 **用户管理** - 资料、设置、团队、统计
- 🔑 **API Key 管理** - 列表、创建、更新、撤销、验证
- 🤖 **智能体** - 创建、执行、聊天、会话、记忆
- 📋 **任务** - 列表、执行、日志、统计
- 📦 **存储** - 文件/文件夹上传、列表、删除、搜索
- 🔄 **自动重试** - 网络错误自动重试
- 📊 **统一错误** - `GeniSpaceError` 与 `code` / `status_code`

## 🚀 Installation

```bash
pip install genispace
```

或从源码安装（开发/未发布时）：

```bash
pip install -e .
# 或仅依赖
pip install -r requirements.txt
```

## 🔧 Quick Start

### Basic Usage

```python
from genispace import GeniSpace

# 支持 api_key / base_url (Python) 或 apiKey / baseURL (JS 风格)
client = GeniSpace(
    api_key="your-api-key-here",
    base_url="https://api.genispace.ai",  # 可选，默认
    timeout=30000,   # 可选，毫秒
    retries=3,       # 可选
)

# 获取当前用户
try:
    user = client.users.get_profile()
    print("Current user:", user)
except Exception as e:
    print("Failed:", e)
```

### 使用环境变量

```python
import os
from genispace import GeniSpace

client = GeniSpace(
    api_key=os.environ.get("GENISPACE_API_KEY", ""),
    base_url=os.environ.get("GENISPACE_BASE_URL", "https://api.genispace.ai"),
)
```

### 错误处理

```python
from genispace import GeniSpace, GeniSpaceError

try:
    result = client.agents.execute("agent-id", {"inputs": {}})
except GeniSpaceError as e:
    if e.code == "UNAUTHORIZED":
        print("API key invalid or expired")
    elif e.code == "RATE_LIMIT_EXCEEDED":
        print("Rate limit exceeded")
    else:
        print("API error:", e.message, e.code, e.status_code)
```

## 📚 API Reference

### User Management (Users)

```python
# 获取用户资料
profile = client.users.get_profile()

# 更新资料
client.users.update_profile({"name": "New Name", "company": "New Company"})

# 修改密码
client.users.update_password({
    "currentPassword": "current-password",
    "newPassword": "new-password",
})

# 获取/更新设置（teamId + preferences）
settings = client.users.get_settings()
client.users.update_settings({"preferences": {"theme": "dark"}})

# 绑定手机
client.users.bind_phone("+8613800138000")

# 团队列表
teams = client.users.get_teams()

# 用户统计
stats = client.users.get_statistics()
```

### API Key Management (ApiKeys)

```python
# 列表
api_keys = client.api_keys.list()

# 创建
new_key = client.api_keys.create({
    "name": "Development Key",
    "application": "Client App",
    "expiresAt": "2025-12-31T23:59:59Z",
    "permissions": ["read:tasks", "write:agents"],
})
print("New key (only at creation):", new_key.get("key"))

# 更新 / 撤销
client.api_keys.update("key-id", {"name": "Updated Name"})
client.api_keys.revoke("key-id")

# 验证（无认证请求）
validation = client.api_keys.validate("your-api-key-to-check")
print("Valid:", validation.get("valid"))
if validation.get("keyInfo"):
    print("Owner:", validation["keyInfo"]["owner"]["name"])

# 团队相关
client.api_keys.list_team_keys("team-id")
client.api_keys.list_member_keys("team-id", "member-id")
client.api_keys.revoke_member_key("team-id", "member-id", "key-id")
```

### Agent Management (Agents)

```python
# 列表（支持 page, limit, agentType, search）
result = client.agents.list({"page": 1, "limit": 20, "agentType": "CHAT"})

# 创建
agent = client.agents.create({
    "name": "Customer Service Assistant",
    "model": "gpt-4",
    "systemPrompt": "You are a professional customer service assistant",
    "agentType": "CHAT",
    "description": "Customer service assistant",
})

# 聊天
response = client.agents.chat(agent["id"], {
    "contents": [{"type": "text", "text": "Hello, I need help"}],
    "session_id": "session-123",
    "stream": False,
})

# 执行任务
result = client.agents.execute(agent["id"], {
    "inputs": {"query": "Analyze this document", "memory": True},
    "settings": {"temperature": 0.7, "maxTokens": 2000},
})

# 会话
session = client.agents.create_session({
    "userAgentId": agent["id"],
    "title": "Customer Service Chat",
    "sessionType": "chat",
})
sessions = client.agents.get_sessions()
client.agents.get_session(session["sessionId"])
client.agents.update_session(session["sessionId"], {"title": "New Title"})
client.agents.delete_session(session["sessionId"])

# 记忆
client.agents.get_memory(agent["id"])
client.agents.create_memory(agent["id"], {"content": "User prefers dark mode"})
client.agents.search_memory(agent["id"], {"query": "preference"})
client.agents.clear_session_memory(agent["id"], session["sessionId"])
```

### Task Management (Tasks)

```python
# 列表（返回 { "data": [...], "pagination": {...} }）
result = client.tasks.list({
    "status": "COMPLETED",
    "type": "SCHEDULED",
    "page": 1,
    "limit": 10,
})
tasks = result["data"]
pagination = result["pagination"]

# 执行
execution = client.tasks.execute("task-id", {"param": "value"})

# 详情与执行记录
task = client.tasks.get_task("task-id")
execution_detail = client.tasks.get_execution("execution-id")
schema = client.tasks.get_schema("task-id")

# 运行状态与日志
run_status = client.tasks.get_run_status("task-execution-id")
client.tasks.cancel_execution("execution-id")
stats = client.tasks.get_task_stats("task-id")
logs = client.tasks.get_execution_logs_paginated("execution-id", {"page": 1})
```

### Storage

```python
# 上传（file 可为路径、file-like、或 (filename, fileobj)）
file_info = client.storage.upload_file("/path/to/file.txt", options={"folderId": "folder-id"})
# 或
with open("file.txt", "rb") as f:
    file_info = client.storage.upload_file(f, options={"fileName": "file.txt"})

# 文件列表与操作
files = client.storage.list_files({"folderId": "folder-id"})
file_info = client.storage.get_file("file-id")
content = client.storage.get_file_content("file-id")  # bytes
client.storage.delete_file("file-id")
client.storage.delete_files(["id1", "id2"])
client.storage.rename_file("file-id", "new-name.txt")
client.storage.move_file("file-id", "target-folder-id")

# 文件夹
folder = client.storage.create_folder("Folder", parent_id="parent-id")
folders = client.storage.list_folders("parent-id")
client.storage.rename_folder("folder-id", "New Name")
client.storage.delete_folder("folder-id")

# 批量删除与统计
client.storage.batch_delete([{"id": "id1", "type": "file"}, {"id": "id2", "type": "folder"}])
stats = client.storage.get_stats()
search_result = client.storage.search_files("query", {"page": 1})
```

## 🔐 Authentication and Security

- 在 [GeniSpace 平台](https://genispace.ai) → 设置 → API Keys 创建密钥。
- 建议使用环境变量：`GENISPACE_API_KEY`、`GENISPACE_BASE_URL`。

## 🛠️ Advanced Usage

### 运行时更新配置

```python
client.update_api_key("new-api-key")
client.update_base_url("https://custom-api.example.com")
config = client.get_config()
```

### 分页示例

```python
def get_all_tasks(client):
    all_tasks = []
    page = 1
    while True:
        result = client.tasks.list({"page": page, "limit": 100})
        all_tasks.extend(result["data"])
        pagination = result.get("pagination", {})
        if page >= pagination.get("pages", 1):
            break
        page += 1
    return all_tasks
```

## 🧪 Testing

对 **Users、ApiKeys、Agents、Tasks、Storage** 各资源均提供单元测试（Mock HTTP，无需真实 API）：

```bash
# 安装开发依赖
pip install -r requirements-dev.txt

# 运行全部测试
PYTHONPATH=. python -m pytest tests/ -v

# 按资源运行
PYTHONPATH=. python -m pytest tests/test_users.py tests/test_api_keys.py -v
PYTHONPATH=. python -m pytest tests/test_agents.py tests/test_tasks.py tests/test_storage.py -v
PYTHONPATH=. python -m pytest tests/test_client.py -v
```

测试覆盖：`client`（配置、错误）、`users`（profile/settings/teams/stats）、`api_keys`（list/create/update/revoke/validate/team）、`agents`（list/create/execute/chat/sessions/memory）、`tasks`（list/execute/executions/schema/run status/stats）、`storage`（upload/list/get/delete/folders/stats/search）。

## 📦 Publishing（发布到 PyPI）

### 自动发布（GitHub Actions）

- 推送 **tag** `v*.*.*`（如 `v1.0.1`）到默认分支时，`.github/workflows/publish.yml` 会自动：
  - 从 tag 解析版本并写入 `pyproject.toml`
  - 执行 `python -m build` 构建 sdist + wheel
  - 使用 `twine upload` 发布到 PyPI
- 需在仓库 **Secrets** 中配置 `PYPI_API_TOKEN`（PyPI 账户 → Account settings → API tokens）。

### 手动发布

```bash
# 1. 安装构建与上传工具
pip install build twine

# 2. 在 pyproject.toml 中确认 version

# 3. 构建
python -m build

# 4. 上传到 PyPI（需配置 TWINE_USERNAME=__token__ 与 TWINE_PASSWORD=PyPI token）
twine upload dist/*

# 测试 PyPI（可选）
twine upload --repository testpypi dist/*
```

## 🔗 Related Links

- **Website**: [https://genispace.ai](https://genispace.ai)
- **Documentation**: [https://docs.genispace.ai](https://docs.genispace.ai)
- **JavaScript SDK**: [sdk-javascript](https://github.com/genispace/sdk-javascript)（接口对齐参考）
- **Issue Reports**: [GitHub Issues](https://github.com/genispace/sdk-python/issues)

## 📄 License

MIT License.

---

**Built by [GeniSpace.ai Dev Team](https://genispace.ai)**
