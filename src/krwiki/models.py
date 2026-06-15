from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class WikiPage:
    id: str
    title: str
    type: str
    status: str
    path: Path
    body: str
    tags: list[str] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)
    related: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self, include_body: bool = True) -> dict[str, Any]:
        result = {
            "id": self.id,
            "title": self.title,
            "type": self.type,
            "status": self.status,
            "path": str(self.path),
            "tags": self.tags,
            "sources": self.sources,
            "related": self.related,
            **self.metadata,
        }
        if include_body:
            result["body"] = self.body
        return result


@dataclass
class SearchResult:
    page: WikiPage
    score: float
    snippet: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "score": round(self.score, 3),
            "snippet": self.snippet,
            **self.page.to_dict(include_body=False),
        }

