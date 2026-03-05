"""
存储管理资源 - Mirrors sdk-javascript/src/resources/storage.ts
"""
from typing import Any, Dict, List, Optional

from ..client.base import BaseClient


class Storage(BaseClient):
    """存储管理资源"""

    def upload_file(
        self,
        file: Any,
        options: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        上传文件。
        file: 文件路径(str)、file-like 对象、或 (filename, fileobj) 元组。
        options: folderId, folderPath, fileName
        """
        opts = options or {}
        if isinstance(file, str):
            with open(file, "rb") as f:
                name = opts.get("fileName") or file.split("/")[-1].split("\\")[-1]
                files = {"file": (name, f)}
                data = {}
                if opts.get("folderId"):
                    data["folderId"] = opts["folderId"]
                if opts.get("folderPath"):
                    data["path"] = opts["folderPath"]
                r = self.post("/storage/files/upload", data=data, files=files)
        elif hasattr(file, "read"):
            name = opts.get("fileName") or getattr(file, "name", "file")
            files = {"file": (name, file)}
            data = {}
            if opts.get("folderId"):
                data["folderId"] = opts["folderId"]
            if opts.get("folderPath"):
                data["path"] = opts["folderPath"]
            r = self.post("/storage/files/upload", data=data, files=files)
        elif isinstance(file, (list, tuple)) and len(file) >= 2:
            files = {"file": (file[0], file[1])}
            data = {}
            if opts.get("folderId"):
                data["folderId"] = opts["folderId"]
            if opts.get("folderPath"):
                data["path"] = opts["folderPath"]
            r = self.post("/storage/files/upload", data=data, files=files)
        else:
            raise ValueError("file must be path, file-like, or (filename, fileobj)")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def list_files(
        self,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """获取文件列表"""
        r = self.get("/storage/files", params=params or {})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_file(self, file_id: str) -> Dict[str, Any]:
        """获取文件信息"""
        r = self.get(f"/storage/files/{file_id}")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_file_content(self, file_id: str) -> bytes:
        """获取文件内容（私有存储桶）"""
        url = self._url(f"/storage/files/{file_id}/content")
        resp = self._session.get(url, timeout=self.config.get("timeout", 30) / 1000.0)
        resp.raise_for_status()
        return resp.content

    def delete_file(self, file_id: str) -> None:
        """删除文件"""
        self.delete(f"/storage/files/{file_id}")

    def delete_files(self, file_ids: List[str]) -> Dict[str, Any]:
        """批量删除文件"""
        r = self.post("/storage/files/batch-delete", {"fileIds": file_ids})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def rename_file(self, file_id: str, name: str) -> None:
        """重命名文件"""
        self.patch(f"/storage/files/{file_id}/rename", {"name": name})

    def move_file(self, file_id: str, folder_id: Optional[str]) -> None:
        """移动文件。folder_id 为 None 表示根目录"""
        self.patch(f"/storage/files/{file_id}/move", {"folderId": folder_id})

    def create_folder(
        self,
        name: str,
        parent_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """创建文件夹"""
        r = self.post("/storage/folders", {"name": name, "parentId": parent_id})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def list_folders(self, parent_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """获取文件夹列表"""
        r = self.get("/storage/folders", params={"parentId": parent_id})
        data = r.get("data") if isinstance(r, dict) and "data" in r else r
        return data if isinstance(data, list) else []

    def rename_folder(self, folder_id: str, name: str) -> None:
        """重命名文件夹"""
        self.patch(f"/storage/folders/{folder_id}/rename", {"name": name})

    def delete_folder(self, folder_id: str) -> None:
        """删除文件夹"""
        self.delete(f"/storage/folders/{folder_id}")

    def batch_delete(
        self,
        items: List[Dict[str, str]],
    ) -> Dict[str, Any]:
        """批量删除（文件或文件夹）。items: [{"id": "...", "type": "file"|"folder"}]"""
        r = self.post("/storage/batch-delete", {"items": items})
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def get_stats(self) -> Dict[str, Any]:
        """获取存储统计信息"""
        r = self.get("/storage/stats")
        return r.get("data") if isinstance(r, dict) and "data" in r else r

    def search_files(
        self,
        query: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """搜索文件和文件夹"""
        r = self.get("/storage/search", params={"query": query, **(params or {})})
        return r.get("data") if isinstance(r, dict) and "data" in r else r
