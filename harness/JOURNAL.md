# Journal

## 2026-06-14 - Initial Decision Round

- Selected the domain `Knowledge-Enhanced LLM Reasoning`.
- Chose Markdown as the durable Wiki format.
- Chose a dependency-free local web viewer as the default runtime.
- Chose optional OpenAI Responses API support for generative answers.
- Chose stdio MCP so Codex, Claude, or another MCP client can use the same Wiki.
- Chose three paper tiers: `core`, `adjacent`, and `background`.
- Expanded the collection window to 2023 through currently public 2026 papers.
- Decided that source updates create proposals and history instead of silent overwrite.

## 2026-06-14 - Implementation Round

- Created the Contract, Procedure, Journal, and Preference harness.
- Added a curated publication catalog with official proceedings or DOI links.
- Added local grounded QA so the demo remains usable without a paid API key.
- Added a three-pane viewer with a dedicated Wiki Agent panel.

## 2026-06-14 - Verification Round

- Generated 47 Wiki pages from 36 papers and 10 concepts plus one index.
- Verified nine MCP tools through an actual stdio client session.
- Added Korean particle normalization and year/venue query filters after browser testing.
- Passed repository, source versioning, HTTP API, and question Agent tests.
- Captured the 1440x900 MVP GUI and prepared the five-file submission package.

## 2026-06-14 - Scope Expansion Round

- Expanded the collection window from 2023-2026 to 2022-2026.
- Added The Web Conference (WWW) to the venue set.
- Increased the curated catalog from 36 to 67 papers.
- Added `track` and `presentation_type` to every paper.
- Verified ICLR presentation labels through OpenReview metadata.
- Kept other presentation labels as `not-specified` when no official public
  category was available.

## 2026-06-14 - Reading Experience Round

- Removed the fixed minimum viewport height that blocked access to lower items.
- Made the paper list, Wiki document, and Agent conversation independently
  scrollable with visible scrollbar tracks.
- Added keyboard focus targets to all three scroll regions.
- Expanded all ten concept pages with components, workflows, LLM connections,
  research questions, and limitations.
- Added regression coverage so generated concept pages cannot silently return
  to one-line descriptions.

## 2026-06-14 - Paper Explanation Round

- Replaced the generic research-problem paragraph shared by all papers.
- Added paper-specific motivation, target problem, method overview, method
  workflow, and contribution sections to all 67 paper pages.
- Used curated summaries and topic classifications to explain the papers
  without inventing experimental numbers or unsupported implementation detail.
- Added separate explanation patterns for method, survey, and evaluation
  papers.
