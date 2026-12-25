# Name things by meaning

Follow local conventions first. Use domain nouns for concepts, verbs for commands and predicates for booleans. Distinguish requested, accepted and completed states. Put units in names. Prefer `retryDelayMs` in TypeScript and `retry_delay_ms` in Python or SQL where consistent. Replace vague names like `processData` with the actual effect, such as `writeInvoiceCsv`.

Check public names against clients, logs, schemas and serialized data. Plan compatibility for any externally visible rename.
