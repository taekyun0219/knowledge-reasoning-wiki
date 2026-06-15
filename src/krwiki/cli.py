from __future__ import annotations

import argparse
import json
from pathlib import Path

from .agent import WikiAgent
from .repository import WikiRepository
from .server import serve
from .source_registry import SourceRegistry


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="krwiki")
    parser.add_argument("--root", default=str(Path.cwd()))
    sub = parser.add_subparsers(dest="command", required=True)

    serve_parser = sub.add_parser("serve")
    serve_parser.add_argument("--host", default="127.0.0.1")
    serve_parser.add_argument("--port", type=int, default=8765)

    search_parser = sub.add_parser("search")
    search_parser.add_argument("query")
    search_parser.add_argument("--limit", type=int, default=8)

    get_parser = sub.add_parser("get")
    get_parser.add_argument("page_id")

    ask_parser = sub.add_parser("ask")
    ask_parser.add_argument("question")

    sub.add_parser("validate")

    source_parser = sub.add_parser("source-add")
    source_parser.add_argument("title")
    source_parser.add_argument("uri")
    source_parser.add_argument("--local-path")

    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    repo = WikiRepository(root)

    if args.command == "serve":
        serve(root=root, host=args.host, port=args.port)
        return 0
    if args.command == "search":
        print(
            json.dumps(
                [item.to_dict() for item in repo.search(args.query, limit=args.limit)],
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0
    if args.command == "get":
        page = repo.get_page(args.page_id)
        print(json.dumps(page.to_dict() if page else None, ensure_ascii=False, indent=2))
        return 0 if page else 1
    if args.command == "ask":
        print(json.dumps(WikiAgent(repo).ask(args.question), ensure_ascii=False, indent=2))
        return 0
    if args.command == "validate":
        result = repo.validate()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ok"] else 1
    if args.command == "source-add":
        record = SourceRegistry(root).register(
            title=args.title,
            uri=args.uri,
            local_path=args.local_path,
        )
        print(json.dumps(record, ensure_ascii=False, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
