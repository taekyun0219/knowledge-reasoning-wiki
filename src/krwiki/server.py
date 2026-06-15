from __future__ import annotations

import argparse
import importlib.util
import json
import mimetypes
import os
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .agent import WikiAgent
from .repository import WikiRepository


class WikiRequestHandler(BaseHTTPRequestHandler):
    server_version = "KnowledgeReasoningWiki/0.1"

    @property
    def app(self) -> "WikiHTTPServer":
        return self.server  # type: ignore[return-value]

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path.startswith("/api/"):
            self._handle_api_get(parsed.path, parse_qs(parsed.query))
            return
        self._serve_static(parsed.path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/ask":
            self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
            question = str(payload.get("question", "")).strip()
        except (ValueError, json.JSONDecodeError):
            self._json({"error": "invalid JSON"}, HTTPStatus.BAD_REQUEST)
            return
        if not question:
            self._json({"error": "question is required"}, HTTPStatus.BAD_REQUEST)
            return
        self._json(self.app.agent.ask(question))

    def _handle_api_get(self, path: str, query: dict[str, list[str]]) -> None:
        repo = self.app.repository
        if path == "/api/pages":
            pages = [page.to_dict(include_body=False) for page in repo.list_pages()]
            self._json({"pages": pages, "count": len(pages)})
            return
        if path == "/api/page":
            page_id = query.get("id", [""])[0]
            page = repo.get_page(page_id)
            if page is None:
                self._json({"error": "page not found"}, HTTPStatus.NOT_FOUND)
                return
            self._json(page.to_dict())
            return
        if path == "/api/search":
            search_query = query.get("q", [""])[0]
            self._json(
                {
                    "query": search_query,
                    "results": [item.to_dict() for item in repo.search(search_query)],
                }
            )
            return
        if path == "/api/graph":
            self._json(repo.graph())
            return
        if path == "/api/validate":
            self._json(repo.validate())
            return
        if path == "/api/sources":
            self._json({"sources": repo.list_sources()})
            return
        if path == "/api/status":
            validation = repo.validate()
            self._json(
                {
                    "name": "Knowledge Reasoning Wiki",
                    "page_count": validation["page_count"],
                    "source_count": validation["source_count"],
                    "validation_ok": validation["ok"],
                    "agent_mode": (
                        "openai-responses"
                        if os.getenv("OPENAI_API_KEY", "").strip()
                        and importlib.util.find_spec("openai") is not None
                        else "local-grounded"
                    ),
                }
            )
            return
        self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)

    def _serve_static(self, path: str) -> None:
        relative = "index.html" if path in {"", "/"} else path.lstrip("/")
        candidate = (self.app.static_dir / relative).resolve()
        if self.app.static_dir.resolve() not in candidate.parents and candidate != self.app.static_dir.resolve():
            self.send_error(HTTPStatus.FORBIDDEN)
            return
        if not candidate.is_file():
            candidate = self.app.static_dir / "index.html"
        content = candidate.read_bytes()
        content_type, _ = mimetypes.guess_type(candidate.name)
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type or "application/octet-stream")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def _json(self, payload: object, status: HTTPStatus = HTTPStatus.OK) -> None:
        content = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format: str, *args: object) -> None:
        if os.getenv("KRWIKI_QUIET") != "1":
            super().log_message(format, *args)


class WikiHTTPServer(ThreadingHTTPServer):
    def __init__(self, address: tuple[str, int], root: Path):
        self.root = root
        self.static_dir = root / "app" / "static"
        self.repository = WikiRepository(root)
        self.agent = WikiAgent(self.repository)
        super().__init__(address, WikiRequestHandler)


def serve(root: Path, host: str = "127.0.0.1", port: int = 8765, open_browser: bool = False) -> None:
    server = WikiHTTPServer((host, port), root)
    url = f"http://{host}:{port}"
    print(f"Knowledge Reasoning Wiki: {url}")
    print("Press Ctrl+C to stop.")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default=os.getenv("KRWIKI_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.getenv("KRWIKI_PORT", "8765")))
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    serve(root, args.host, args.port, args.open)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
