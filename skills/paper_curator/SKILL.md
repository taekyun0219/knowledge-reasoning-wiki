---
name: paper-curator
description: Register, classify, summarize, connect, and validate research papers for the Knowledge Reasoning Wiki.
---

# Paper Curator

## Inputs

- Official paper URL, DOI, PDF, or Markdown note.
- Optional venue/year hints.

## Workflow

1. Read `AGENTS.md`, `RULES.md`, and `harness/PREFERENCE.md`.
2. Search `data/papers.json` and `wiki/` for duplicates.
3. Verify title, venue, year, track, presentation type, and publication URL.
4. Use an official public source for `oral`, `spotlight`, `highlight`, or
   `poster`; otherwise store `not-specified`.
5. Assign one tier:
   - `core`: directly combines structured knowledge and LLM reasoning.
   - `adjacent`: supports construction, completion, retrieval, or evaluation.
   - `background`: general reasoning required to understand the field.
6. Write a Korean summary without unsupported numerical claims.
7. Link at least two concepts.
8. Create a proposal when updating an existing reviewed page.
9. Run the validator and record the accepted change in the Journal.

## Output

A paper page with:

- one-line definition,
- problem,
- method,
- role of knowledge,
- reasoning mechanism,
- contribution,
- limitations,
- track and presentation type,
- related pages,
- original publication link.
