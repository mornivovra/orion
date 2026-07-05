# Security

Orion handles sensitive mailbox data and must default to least privilege.

## Requirements

- OAuth only for Gmail and other modern providers.
- Never store mailbox passwords.
- Encrypt refresh tokens at rest.
- Audit sensitive actions.
- Validate all external inputs.
- Require approval before destructive cleanup actions.
- Design for secret rotation.

## Threats To Model Early

- Token leakage
- SSRF through attachment or image fetching
- XSS in rendered email content
- CSRF on destructive actions
- SQL injection in search and filters
- Plugin privilege escalation
