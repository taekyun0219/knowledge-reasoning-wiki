# Knowledge Reasoning Wiki Agent Contract

## Mission

Maintain a source-grounded wiki about knowledge graphs, knowledge-based learning,
and LLM reasoning. The agent is a maintainer, not an unrestricted text generator.

## Required Behavior

1. Search existing wiki pages before creating a page.
2. Preserve source URLs and publication metadata.
3. Separate source facts from the agent's interpretation.
4. Use `core`, `adjacent`, or `background` for paper scope.
5. Record track and presentation type; use `not-specified` without official evidence.
6. Propose changes before replacing reviewed content.
7. Run `python hooks/validate_wiki.py` after wiki edits.
8. Record accepted maintenance work in `harness/JOURNAL.md`.

## Answer Policy

- Search the wiki before answering.
- Cite the page IDs used for the answer.
- Say when the wiki does not contain enough evidence.
- Do not invent paper titles, venues, years, results, or URLs.

## Write Permissions

- May create or update files under `wiki/`, `data/sources/`, and `data/proposals/`.
- Must not overwrite files under `raw/`.
- Must not apply a proposal marked `needs-review`.
- Must keep user preferences in `harness/PREFERENCE.md`.

## Verification Commands

```bash
python3 scripts/build_wiki.py
python3 hooks/validate_wiki.py
python3 -m unittest discover -s tests -v
```
