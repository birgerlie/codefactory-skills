# Enforce access at the boundary

Identify the authenticated actor, requested resource, action and ownership. Enforce permissions at every trusted entry point, including exports and background jobs. Minimize returned fields, validate inputs and redact sensitive logs. Use the project’s established identity and secret management mechanisms.

With isolated test accounts verify that denied operations return no protected data and cause no stored effects. Include cross-account and expired-session cases.
