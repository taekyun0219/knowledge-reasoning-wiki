from __future__ import annotations

from pathlib import Path
from typing import Any

from .agent import WikiAgent
from .repository import WikiRepository
from .source_registry import SourceRegistry

ROOT = Path(__file__).resolve().parents[2]
REPOSITORY = WikiRepository(ROOT)
AGENT = WikiAgent(REPOSITORY)
SOURCES = SourceRegistry(ROOT)


def _create_server():
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as exc:
        raise RuntimeError(
            'MCP dependency is missing. Install with: pip install -e ".[mcp]"'
        ) from exc

    mcp = FastMCP("knowledge-reasoning-wiki")

    @mcp.tool()
    def wiki_search(
        query: str,
        limit: int = 8,
        page_type: str | None = None,
        venue: str | None = None,
        year: int | None = None,
        tier: str | None = None,
        track: str | None = None,
        presentation_type: str | None = None,
    ) -> list[dict[str, Any]]:
        """Search the Wiki before answering or creating content."""
        REPOSITORY.reload()
        return [
            item.to_dict()
            for item in REPOSITORY.search(
                query,
                limit=limit,
                page_type=page_type,
                venue=venue,
                year=year,
                tier=tier,
                track=track,
                presentation_type=presentation_type,
            )
        ]

    @mcp.tool()
    def wiki_get_page(page_id: str) -> dict[str, Any] | None:
        """Read one Wiki page by stable ID."""
        REPOSITORY.reload()
        page = REPOSITORY.get_page(page_id)
        return page.to_dict() if page else None

    @mcp.tool()
    def wiki_list_pages(
        page_type: str | None = None,
        venue: str | None = None,
        year: int | None = None,
        tier: str | None = None,
        track: str | None = None,
        presentation_type: str | None = None,
    ) -> list[dict[str, Any]]:
        """List pages using structured filters."""
        REPOSITORY.reload()
        return [
            page.to_dict(include_body=False)
            for page in REPOSITORY.list_pages(
                page_type=page_type,
                venue=venue,
                year=year,
                tier=tier,
                track=track,
                presentation_type=presentation_type,
            )
        ]

    @mcp.tool()
    def wiki_get_related(page_id: str) -> list[dict[str, Any]]:
        """Return pages linked from a Wiki page."""
        REPOSITORY.reload()
        page = REPOSITORY.get_page(page_id)
        if not page:
            return []
        return [
            related.to_dict(include_body=False)
            for related_id in page.related
            if (related := REPOSITORY.get_page(related_id))
        ]

    @mcp.tool()
    def wiki_graph() -> dict[str, Any]:
        """Return Wiki nodes and edges for visualization."""
        REPOSITORY.reload()
        return REPOSITORY.graph()

    @mcp.tool()
    def wiki_validate() -> dict[str, Any]:
        """Validate schema, source links, duplicate URLs, and internal links."""
        REPOSITORY.reload()
        return REPOSITORY.validate()

    @mcp.tool()
    def wiki_ask(question: str) -> dict[str, Any]:
        """Answer from Wiki evidence and return citations."""
        REPOSITORY.reload()
        return AGENT.ask(question)

    @mcp.tool()
    def source_list() -> list[dict[str, Any]]:
        """List registered source versions."""
        return SOURCES.list()

    @mcp.tool()
    def source_register(
        title: str,
        uri: str,
        source_type: str = "user",
        local_path: str | None = None,
    ) -> dict[str, Any]:
        """Register a source without modifying the original file."""
        return SOURCES.register(
            title=title,
            uri=uri,
            source_type=source_type,
            local_path=local_path,
        )

    return mcp


def main() -> None:
    _create_server().run(transport="stdio")


if __name__ == "__main__":
    main()
