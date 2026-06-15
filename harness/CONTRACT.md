# Contract

## System Promise

The system accepts papers, URLs, Markdown notes, and user questions. It produces:

1. traceable Wiki pages,
2. searchable relationships,
3. source-grounded answers,
4. reviewable update proposals,
5. deterministic validation results.

## Invariants

- Original sources are never modified.
- Every paper page has a venue, year, track, tier, presentation type, and publication URL.
- Presentation labels are never inferred without an official public signal.
- Every answer reports the Wiki pages used as evidence.
- Missing evidence is reported instead of guessed.
- Reviewed pages retain change history.

## Agent Boundary

The Wiki Agent may search, summarize, connect, and propose. Applying destructive
or provenance-changing edits requires an explicit review state.
