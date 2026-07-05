# Plugin SDK

Plugins are first-class extensions that subscribe to Orion events and call approved APIs.

## Initial Contract

- Plugins consume domain events.
- Plugins must declare required permissions.
- Plugins must not access provider credentials directly.
- Plugins must not require core code changes.

## Example Events

- `EmailReceived`
- `ClassificationCompleted`
- `CleanupSuggested`
- `AnalyticsUpdated`

The first SDK implementation should define plugin manifests, permission scopes, event subscriptions, and a sandboxed execution model.
