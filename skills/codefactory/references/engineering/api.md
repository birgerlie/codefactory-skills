# Maintain contracts

Identify callers and document input validation, authorization, output shape, error categories, timeouts and retry semantics. Distinguish omitted values from null. Scope idempotency keys to the actor and action. Check an older caller against the new provider and vice versa when both versions can coexist.

For agent tools describe side effects and required permissions. Test malformed input, denied access and a retry after a lost response.
