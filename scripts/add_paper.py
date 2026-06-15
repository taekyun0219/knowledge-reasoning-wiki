from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "papers.json"
ALLOWED_VENUES = {
    "ICLR",
    "ICML",
    "KDD",
    "NeurIPS",
    "AAAI",
    "CIKM",
    "EMNLP",
    "ACL",
    "EACL",
    "WWW",
}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:72] or "paper"


def main() -> int:
    parser = argparse.ArgumentParser(description="Add one paper to the Wiki catalog.")
    parser.add_argument("--title", required=True)
    parser.add_argument("--year", required=True, type=int, choices=range(2022, 2027))
    parser.add_argument("--venue", required=True, choices=sorted(ALLOWED_VENUES))
    parser.add_argument("--url", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--contribution", required=True)
    parser.add_argument("--limitations", required=True)
    parser.add_argument("--topics", required=True, help="Comma-separated topic IDs")
    parser.add_argument(
        "--tier", choices=["core", "adjacent", "background"], default="core"
    )
    parser.add_argument("--track", default="Main Proceedings")
    parser.add_argument(
        "--presentation-type",
        choices=["poster", "spotlight", "highlight", "oral", "not-specified"],
        default="not-specified",
    )
    parser.add_argument("--presentation-source-url")
    args = parser.parse_args()

    papers = json.loads(CATALOG.read_text(encoding="utf-8"))
    paper_id = f"paper-{args.year}-{args.venue.lower()}-{slugify(args.title)}"
    if any(item["id"] == paper_id or item["official_url"] == args.url for item in papers):
        parser.error("A paper with the same generated ID or URL already exists.")

    papers.append(
        {
            "id": paper_id,
            "title": args.title,
            "year": args.year,
            "venue": args.venue,
            "tier": args.tier,
            "track": args.track,
            "presentation_type": args.presentation_type,
            "official_url": args.url,
            "topics": [item.strip() for item in args.topics.split(",") if item.strip()],
            "summary": args.summary,
            "contribution": args.contribution,
            "limitations": args.limitations,
        }
    )
    if args.presentation_source_url:
        papers[-1]["presentation_source_url"] = args.presentation_source_url
    papers.sort(key=lambda item: (item["year"], item["venue"], item["title"]))
    CATALOG.write_text(
        json.dumps(papers, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_wiki.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "hooks" / "validate_wiki.py")], check=True)
    print(f"added {paper_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
