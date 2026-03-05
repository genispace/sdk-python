"""
GeniSpace API 通用类型定义
Mirrors sdk-javascript/src/types/index.ts
"""
from typing import Any, Dict, List, Optional, TypedDict


class GeniSpaceConfig(TypedDict, total=False):
    apiKey: str
    baseURL: str
    timeout: int
    retries: int
    retryDelay: int


class PaginationParams(TypedDict, total=False):
    page: int
    limit: int


class GeniSpacePaginationResponse(TypedDict):
    page: int
    limit: int
    total: int
    pages: int


# --- User ---
class User(TypedDict, total=False):
    id: str
    email: str
    name: str
    company: Optional[str]
    theme: Optional[str]
    language: Optional[str]
    timeZone: Optional[str]
    createdAt: str
    updatedAt: str


class UserPreferences(TypedDict, total=False):
    theme: Optional[str]
    language: Optional[str]
    timeZone: Optional[str]


class UpdatePasswordRequest(TypedDict):
    currentPassword: str
    newPassword: str


# --- ApiKey ---
class ApiKey(TypedDict, total=False):
    id: str
    name: str
    application: Optional[str]
    expiresAt: Optional[str]
    lastUsedAt: Optional[str]
    createdAt: str
    updatedAt: str
    isRevoked: bool
    permissions: List[str]


class CreateApiKeyRequest(TypedDict, total=False):
    name: str
    application: Optional[str]
    expiresAt: Optional[str]
    permissions: Optional[List[str]]


class GeniSpaceApiKeyResponse(ApiKey, total=False):
    key: str  # 明文密钥，仅在创建时返回


# --- Agent ---
class Agent(TypedDict, total=False):
    id: str
    name: str
    description: Optional[str]
    model: str
    provider: Optional[str]
    promptTemplate: Optional[str]
    systemPrompt: str
    agentType: str
    conversationConfig: Optional[Dict[str, Any]]
    responseConfig: Optional[Dict[str, Any]]
    mcpConfig: Optional[Dict[str, Any]]
    memoryConfig: Optional[Dict[str, Any]]
    webSearchConfig: Optional[Dict[str, Any]]
    createdAt: str
    updatedAt: str


class CreateAgentRequest(TypedDict, total=False):
    name: str
    model: str
    systemPrompt: str
    description: Optional[str]
    promptTemplate: Optional[str]
    agentType: Optional[str]
    conversationConfig: Optional[Dict[str, Any]]
    responseConfig: Optional[Dict[str, Any]]
    mcpConfig: Optional[Dict[str, Any]]
    memoryConfig: Optional[Dict[str, Any]]
    webSearchConfig: Optional[Dict[str, Any]]


class AgentExecuteRequest(TypedDict, total=False):
    inputs: Optional[Dict[str, Any]]
    settings: Optional[Dict[str, Any]]
    stream: Optional[bool]
    session_id: Optional[str]


class AgentChatRequest(TypedDict, total=False):
    contents: List[Dict[str, Any]]
    session_id: Optional[str]
    stream: Optional[bool]
    settings: Optional[Dict[str, Any]]


# --- Task ---
class Task(TypedDict, total=False):
    id: str
    name: str
    description: Optional[str]
    type: str
    priority: str
    status: str
    schedule: Optional[str]
    startDate: Optional[str]
    endDate: Optional[str]
    tags: List[str]
    workflow: Optional[Dict[str, Any]]
    metadata: Optional[Dict[str, Any]]
    envVars: Optional[List[Dict[str, Any]]]
    executionConfig: Optional[Dict[str, Any]]
    errorHandling: Optional[Dict[str, Any]]
    monitoringConfig: Optional[Dict[str, Any]]
    createdAt: str
    updatedAt: str


class TaskExecution(TypedDict, total=False):
    id: str
    taskId: str
    status: str
    startTime: Optional[str]
    endTime: Optional[str]
    duration: Optional[int]
    inputs: Optional[Dict[str, Any]]
    outputs: Optional[Dict[str, Any]]
    error: Optional[str]
    userId: str
    createdAt: str


# --- Storage ---
class StorageFile(TypedDict, total=False):
    id: str
    name: str
    originalName: Optional[str]
    folderId: Optional[str]
    path: str
    url: str
    publicUrl: Optional[str]
    mimeType: str
    size: int
    hash: Optional[str]
    metadata: Optional[Dict[str, Any]]
    folder: Optional[Dict[str, Any]]
    createdAt: str
    updatedAt: str


class StorageFolder(TypedDict, total=False):
    id: str
    name: str
    path: str
    parentId: Optional[str]
    _count: Optional[Dict[str, int]]
    createdAt: str
    updatedAt: str


class GeniSpaceError(Exception):
    """GeniSpace API 错误"""

    def __init__(
        self,
        message: str,
        code: Optional[str] = None,
        status_code: Optional[int] = None,
    ):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status_code = status_code

    def __str__(self) -> str:
        parts = [self.message]
        if self.code:
            parts.append(f" [code={self.code}]")
        if self.status_code is not None:
            parts.append(f" [status={self.status_code}]")
        return "".join(parts)
