# Repository Rules

## Page Identity

- Every page has a stable `id`.
- Paper page IDs use `paper-<year>-<short-slug>`.
- Concept page IDs use `concept-<short-slug>`.
- Renaming a title must not change the page ID.

## Required Metadata

Every Markdown page starts with JSON-compatible YAML front matter containing:

```yaml
---
id: "paper-2024-think-on-graph"
title: "Think-on-Graph"
type: "paper"
status: "reviewed"
tags: ["knowledge-graph", "llm-reasoning"]
sources: ["src-paper-2024-think-on-graph"]
related: ["concept-knowledge-graph", "concept-llm-reasoning"]
updated_at: "2026-06-14"
---
```

Paper pages additionally require `year`, `venue`, `tier`, and `official_url`.
They also require `track` and `presentation_type`. Allowed presentation values
are `poster`, `spotlight`, `highlight`, `oral`, and `not-specified`.

## Source Rules

- `raw/` is immutable input.
- `data/sources/registry.json` is the source-of-truth registry.
- A changed source creates a new version record; it does not erase history.
- Wiki updates must list the source IDs that justify them.

## Content Rules

- Use Korean for explanatory prose and preserve official English paper titles.
- Distinguish verified publication metadata from analysis.
- Avoid unsupported quantitative claims.
- Do not infer presentation type from acceptance alone.
- Internal links use `[[page-id]]`.
- A reviewed page can only be replaced through a recorded proposal.
