# Review a change

Start from the merge base and current head or the supplied diff. Compare against the request. Trace risky changes through callers, storage and UI. Try to disprove each suspected failure. Review comments are evidence to check.

## Expected result

Lead with findings ordered by impact. Include file and line, trigger, consequence and a reproducer. Separate missing tests and unknown CI. If no defect is supported, say what remains untested.

**Methods** · [Risk-based testing](../methods/risk.md) · [Access matrix](../methods/access.md) · [Definition of done](../methods/done.md)

**Engineering** · [Engineering standards](../engineering/index.md) · [Name things by meaning](../engineering/naming.md) · [Check maintainability](../engineering/quality.md) · [Enforce access at the boundary](../engineering/security.md) · [Verify integration](../engineering/integration-review.md) · [Preserve the user journey](../engineering/design-continuity.md)

**Roles** · [Code reviewer](../roles/review.md) · [Security reviewer](../roles/security.md) · [Test engineer](../roles/qa.md)

Check [impact](impact.md) before changes and [consistency](consistency.md) afterward. [Refresh](refresh.md) stale project knowledge.
