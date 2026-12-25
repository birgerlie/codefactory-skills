# Check maintainability

Read the changed code from the caller’s perspective. Look for hidden I/O, ambiguous error handling, unnecessary branches and duplicated decisions. Run the project’s formatter check, type checks, lint and relevant tests where available. Distinguish new failures from the baseline.

For each proposed cleanup, identify the defect or maintenance cost it prevents. Keep unrelated cleanup out of the change.
