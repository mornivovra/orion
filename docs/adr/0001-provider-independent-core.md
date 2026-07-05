# ADR 0001: Provider-Independent Core

## Status

Accepted

## Context

Orion begins with Gmail support but must grow into a Mail Operating System that can support Outlook, Microsoft 365, IMAP, Fastmail, Proton Mail, and other providers.

## Decision

Provider-specific logic is isolated behind adapter implementations of `MailProvider`. Core modules consume Orion domain objects and events only.

## Consequences

- Gmail implementation can move quickly without leaking Gmail concepts into the core.
- Additional providers can be added without redesigning cleanup, analytics, search, plugins, or AI.
- Provider adapters must perform careful mapping and preserve provider-native identifiers for reconciliation.
