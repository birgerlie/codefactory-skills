# Protect stored invariants

Name the source of truth and enforce uniqueness and ownership at the storage boundary. Check transaction isolation, concurrent writes, query count and indexes. Estimate migration cost on representative data. Expand the schema, backfill in restartable batches, verify, switch readers and retire old fields after the compatibility window.

Explain how to recover data written by the new version if application code rolls back.
