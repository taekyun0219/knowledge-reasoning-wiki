# Procedure

## A. Source Ingestion

1. Register the input and calculate a local checksum when possible.
2. Detect duplicates by URL, checksum, title, and publication identifier.
3. Extract publication metadata and candidate concepts.
4. Search existing pages.
5. Create a new-page or update-page proposal.
6. Validate the proposal and source references.
7. Apply the proposal after review.
8. Rebuild the index and graph.
9. Append the result to the Journal.

## B. Question Answering

1. Normalize the question.
2. Search titles, tags, metadata, and page bodies.
3. Load the highest-scoring pages.
4. Generate an answer from those pages only.
5. Attach page citations and source URLs.
6. State limitations when evidence is insufficient.

## C. Source Update

1. Recalculate checksum or fetch metadata.
2. Compare with the latest registered version.
3. Mark unchanged, changed, unavailable, or needs-review.
4. Produce a Wiki diff proposal for changed sources.
5. Preserve the previous source version and Wiki revision.

