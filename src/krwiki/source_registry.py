from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


class SourceRegistry:
    def __init__(self, root: Path):
        self.root = root
        self.path = root / "data" / "sources" / "registry.json"
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def list(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        return json.loads(self.path.read_text(encoding="utf-8"))

    def register(
        self,
        *,
        title: str,
        uri: str,
        source_type: str = "user",
        local_path: str | None = None,
    ) -> dict[str, Any]:
        records = self.list()
        now = datetime.now(UTC).isoformat()
        checksum = self._checksum(local_path) if local_path else None
        for record in records:
            if record.get("uri") == uri:
                previous_checksum = record.get("checksum")
                if checksum and previous_checksum and checksum != previous_checksum:
                    record.setdefault("versions", []).append(
                        {
                            "version": record.get("version", 1),
                            "checksum": previous_checksum,
                            "recorded_at": record.get("last_checked_at"),
                        }
                    )
                    record["version"] = int(record.get("version", 1)) + 1
                    record["checksum"] = checksum
                    record["status"] = "updated"
                else:
                    if checksum and not previous_checksum:
                        record["checksum"] = checksum
                    record["status"] = "unchanged"
                record["title"] = title
                record["source_type"] = source_type
                if local_path:
                    record["local_path"] = local_path
                record["last_checked_at"] = now
                self._write(records)
                return record
            if checksum and record.get("checksum") == checksum:
                record["last_checked_at"] = now
                record["status"] = "duplicate-content"
                self._write(records)
                return record
        existing_numbers = [
            int(record["id"].rsplit("-", 1)[-1])
            for record in records
            if str(record.get("id", "")).startswith("src-user-")
            and str(record["id"]).rsplit("-", 1)[-1].isdigit()
        ]
        source_id = f"src-user-{max(existing_numbers, default=0) + 1:04d}"
        record = {
            "id": source_id,
            "title": title,
            "uri": uri,
            "source_type": source_type,
            "checksum": checksum,
            "version": 1,
            "status": "registered",
            "created_at": now,
            "last_checked_at": now,
        }
        if local_path:
            record["local_path"] = local_path
        records.append(record)
        self._write(records)
        return record

    def _write(self, records: list[dict[str, Any]]) -> None:
        self.path.write_text(
            json.dumps(records, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def _checksum(self, local_path: str) -> str | None:
        path = (self.root / local_path).resolve()
        if not path.is_file() or self.root.resolve() not in path.parents:
            return None
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(65536), b""):
                digest.update(chunk)
        return digest.hexdigest()
