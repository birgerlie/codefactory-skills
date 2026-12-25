# Expand and contract

Add compatible storage or API shapes first. Migrate writers and readers in safe order. Backfill in repeatable batches. Reconcile counts and values before removing old fields.

## Expected result

Give a compatibility matrix and rollback for each step. Remove old support only after observing that no active consumer needs it.
