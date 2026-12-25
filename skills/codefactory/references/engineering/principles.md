# Apply SOLID with concrete examples

**Single responsibility** gives a rule one reason to change. **Open/closed** favors extending a stable contract at a proven variation point. **Liskov substitution** requires replacements to preserve errors, results and side effects. **Interface segregation** keeps callers dependent only on operations they use. **Dependency inversion** keeps policy independent of infrastructure details.

Apply DRY to repeated knowledge, KISS to control flow and YAGNI to speculative flexibility. For example, keep export permissions in one policy and introduce a writer interface only when formats actually vary.
