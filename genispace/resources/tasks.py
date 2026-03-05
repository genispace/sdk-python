"""
任务管理资源 - Mirrors sdk-javascript/src/resources/tasks.ts
"""
from typing import Any, Dict, List, Optional

from ..client.base import BaseClient


class Tasks(BaseClient):
    """任务管理资源"""

    def list(
        self,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取任务列表。返回 { data: List, pagination: Dict }（与 JS SDK 一致）"""
        r = self.get("/tasks", params=params or {})
        if isinstance(r, dict) and "data" in r:
            inner = r["data"]
            if isinstance(inner, dict) and "data" in inner:
                return inner
            return {"data": inner if isinstance(inner, list) else [], "pagination": r.get("pagination", {})}
        return {"data": r if isinstance(r, list) else [], "pagination": {}}

    def get_executions(
        self,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取任务执行记录列表"""
        r = self.get("/tasks/executes", params=params or {})
        if isinstance(r, dict) and "data" in r:
            return r
        return {"data": r if isinstance(r, list) else [], "pagination": {}}

    def get_task(self, task_id: str) -> Dict[str, Any]:
        """获取任务详情"""
        r = self.get(f"/tasks/{task_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def execute(
        self,
        task_id: str,
        inputs: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """执行任务"""
        r = self.post(f"/tasks/{task_id}/execute", inputs or {})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_execution(self, execution_id: str) -> Dict[str, Any]:
        """获取任务执行详情"""
        r = self.get(f"/tasks/executions/{execution_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_schema(self, task_id: str) -> Dict[str, Any]:
        """获取任务输入参数定义"""
        r = self.get(f"/tasks/{task_id}/schema")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def upload_file(
        self,
        file: Any,
        field_id: str,
    ) -> Dict[str, Any]:
        """上传文件到云存储。file 为 file-like 或 (filename, fileobj)"""
        if hasattr(file, "read"):
            files = {"file": (getattr(file, "name", "file"), file)}
        elif isinstance(file, (list, tuple)) and len(file) >= 2:
            files = {"file": (file[0], file[1])}
        else:
            raise ValueError("file must be file-like or (filename, fileobj)")
        r = self.post(
            "/tasks/upload-file",
            data={"fieldId": field_id},
            files=files,
        )
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_run_status(self, task_execution_id: str) -> Dict[str, Any]:
        """获取任务执行状态和日志"""
        r = self.get(f"/tasks/runs/{task_execution_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def cancel_execution(self, execution_id: str) -> None:
        """取消任务执行"""
        self.post(f"/tasks/runs/{execution_id}/cancel")

    def get_task_stats(self, task_id: str) -> Dict[str, Any]:
        """获取任务统计信息"""
        r = self.get(f"/tasks/{task_id}/stats")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_execution_logs_paginated(
        self,
        execution_id: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """分页获取任务执行日志"""
        r = self.get(
            f"/tasks/executions/{execution_id}/logs/paginated",
            params=params or {},
        )
        return r.get("data") if isinstance(r, dict) and "data" in r else r
