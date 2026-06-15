from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any

from .frontmatter import parse_page
from .models import SearchResult, WikiPage

TOKEN_RE = re.compile(r"[0-9A-Za-z가-힣][0-9A-Za-z가-힣+.-]*")
LINK_RE = re.compile(r"\[\[([a-z0-9-]+)\]\]")
KOREAN_SUFFIXES = ("으로", "에서", "에게", "처럼", "보다", "까지", "부터", "와", "과", "을", "를", "이", "가", "은", "는", "의", "년")


def tokenize(text: str) -> list[str]:
    normalized = []
    for raw_token in TOKEN_RE.findall(text):
        token = raw_token.lower()
        for suffix in KOREAN_SUFFIXES:
            if token.endswith(suffix) and len(token) > len(suffix) + 1:
                token = token[: -len(suffix)]
                break
        normalized.append(token)
    return normalized


class WikiRepository:
    def __init__(self, root: Path | str | None = None):
        self.root = Path(root or Path(__file__).resolve().parents[2])
        self.wiki_dir = self.root / "wiki"
        self.source_registry = self.root / "data" / "sources" / "registry.json"
        self.pages: dict[str, WikiPage] = {}
        self.reload()

    def reload(self) -> None:
        pages: dict[str, WikiPage] = {}
        if not self.wiki_dir.exists():
            self.pages = pages
            return
        for path in sorted(self.wiki_dir.rglob("*.md")):
            metadata, body = parse_page(path)
            page_id = str(metadata.pop("id", "")).strip()
            title = str(metadata.pop("title", path.stem)).strip()
            page_type = str(metadata.pop("type", "concept")).strip()
            status = str(metadata.pop("status", "draft")).strip()
            if not page_id:
                continue
            pages[page_id] = WikiPage(
                id=page_id,
                title=title,
                type=page_type,
                status=status,
                path=path.relative_to(self.root),
                body=body,
                tags=list(metadata.pop("tags", [])),
                sources=list(metadata.pop("sources", [])),
                related=list(metadata.pop("related", [])),
                metadata=metadata,
            )
        self.pages = pages

    def list_pages(
        self,
        *,
        page_type: str | None = None,
        venue: str | None = None,
        year: int | None = None,
        tier: str | None = None,
        track: str | None = None,
        presentation_type: str | None = None,
    ) -> list[WikiPage]:
        result = []
        for page in self.pages.values():
            if page_type and page.type != page_type:
                continue
            if venue and str(page.metadata.get("venue", "")).lower() != venue.lower():
                continue
            if year and int(page.metadata.get("year", 0) or 0) != year:
                continue
            if tier and page.metadata.get("tier") != tier:
                continue
            if track and str(page.metadata.get("track", "")).lower() != track.lower():
                continue
            if (
                presentation_type
                and page.metadata.get("presentation_type") != presentation_type
            ):
                continue
            result.append(page)
        return sorted(
            result,
            key=lambda page: (
                page.type != "index",
                -(int(page.metadata.get("year", 0) or 0)),
                page.title.lower(),
            ),
        )

    def get_page(self, page_id: str) -> WikiPage | None:
        return self.pages.get(page_id)

    def search(
        self,
        query: str,
        *,
        limit: int = 8,
        page_type: str | None = None,
        venue: str | None = None,
        year: int | None = None,
        tier: str | None = None,
        track: str | None = None,
        presentation_type: str | None = None,
    ) -> list[SearchResult]:
        query_tokens = tokenize(query)
        if not query_tokens:
            return []
        query_counts = Counter(query_tokens)
        results: list[SearchResult] = []
        for page in self.list_pages(
            page_type=page_type,
            venue=venue,
            year=year,
            tier=tier,
            track=track,
            presentation_type=presentation_type,
        ):
            title_tokens = tokenize(page.title)
            tag_tokens = tokenize(" ".join(page.tags))
            body_tokens = tokenize(page.body)
            meta_tokens = tokenize(
                " ".join(
                    str(page.metadata.get(key, ""))
                    for key in (
                        "venue",
                        "year",
                        "tier",
                        "track",
                        "presentation_type",
                        "one_line",
                    )
                )
            )
            counts = Counter(body_tokens + meta_tokens)
            score = 0.0
            for token, query_count in query_counts.items():
                if token in title_tokens:
                    score += 8.0 * query_count
                if token in tag_tokens:
                    score += 5.0 * query_count
                if token in counts:
                    score += (1.0 + math.log1p(counts[token])) * query_count
            normalized_query = query.lower().strip()
            if normalized_query and normalized_query in page.title.lower():
                score += 12.0
            if score <= 0:
                continue
            results.append(
                SearchResult(
                    page=page,
                    score=score,
                    snippet=self._snippet(page.body, query_tokens),
                )
            )
        results.sort(key=lambda item: (-item.score, item.page.title.lower()))
        return results[: max(1, min(limit, 50))]

    @staticmethod
    def _snippet(body: str, query_tokens: list[str], size: int = 220) -> str:
        text = re.sub(r"[#>*_`\[\]]", " ", body)
        text = re.sub(r"\s+", " ", text).strip()
        lower = text.lower()
        positions = [lower.find(token) for token in query_tokens if lower.find(token) >= 0]
        start = max(0, (min(positions) if positions else 0) - 60)
        snippet = text[start : start + size]
        if start:
            snippet = "…" + snippet
        if start + size < len(text):
            snippet += "…"
        return snippet

    def graph(self) -> dict[str, list[dict[str, Any]]]:
        nodes = []
        edges = []
        for page in self.pages.values():
            nodes.append(
                {
                    "id": page.id,
                    "label": page.title,
                    "type": page.type,
                    "year": page.metadata.get("year"),
                    "venue": page.metadata.get("venue"),
                    "tier": page.metadata.get("tier"),
                    "track": page.metadata.get("track"),
                    "presentation_type": page.metadata.get("presentation_type"),
                }
            )
            for target in page.related:
                if target in self.pages:
                    edges.append({"source": page.id, "target": target, "type": "related"})
        return {"nodes": nodes, "edges": edges}

    def list_sources(self) -> list[dict[str, Any]]:
        if not self.source_registry.exists():
            return []
        return json.loads(self.source_registry.read_text(encoding="utf-8"))

    def validate(self) -> dict[str, Any]:
        errors: list[str] = []
        warnings: list[str] = []
        required = {"id", "title", "type", "status"}
        paper_required = {
            "year",
            "venue",
            "tier",
            "track",
            "presentation_type",
            "official_url",
        }
        presentation_types = {
            "poster",
            "spotlight",
            "highlight",
            "oral",
            "not-specified",
        }
        seen_urls: dict[str, str] = {}
        source_ids = {str(source.get("id", "")) for source in self.list_sources()}
        for page in self.pages.values():
            available = required | set(page.metadata) | {
                "id",
                "title",
                "type",
                "status",
                "tags",
                "sources",
                "related",
            }
            missing = required - available
            if page.type == "paper":
                missing |= paper_required - available
            if missing:
                errors.append(f"{page.id}: missing {', '.join(sorted(missing))}")
            if page.type == "paper":
                url = str(page.metadata.get("official_url", "")).strip()
                if not url.startswith(("http://", "https://")):
                    errors.append(f"{page.id}: invalid official_url")
                if url in seen_urls:
                    errors.append(f"{page.id}: duplicate URL with {seen_urls[url]}")
                elif url:
                    seen_urls[url] = page.id
                if page.metadata.get("presentation_type") not in presentation_types:
                    errors.append(f"{page.id}: invalid presentation_type")
            for target in page.related:
                if target not in self.pages:
                    errors.append(f"{page.id}: broken related link {target}")
            for target in LINK_RE.findall(page.body):
                if target not in self.pages:
                    errors.append(f"{page.id}: broken body link {target}")
            if not page.sources and page.type == "paper":
                warnings.append(f"{page.id}: no source registry link")
            for source_id in page.sources:
                if source_id not in source_ids:
                    errors.append(f"{page.id}: missing source registry entry {source_id}")
        return {
            "ok": not errors,
            "page_count": len(self.pages),
            "source_count": len(self.list_sources()),
            "errors": errors,
            "warnings": warnings,
        }
