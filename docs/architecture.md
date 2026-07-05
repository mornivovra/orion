# Architecture

Orion is organized around provider-neutral domain models and event-driven workflows.

## Core Boundaries

- Providers implement `MailProvider` and translate external APIs into Orion domain objects.
- The synchronization engine emits domain events such as `EmailReceived` and `EmailUpdated`.
- Cleanup, analytics, notifications, AI, and plugins subscribe to events.
- Destructive operations require explicit approval and audit logging.

## Provider Independence

The backend must not depend on Gmail-specific objects outside a Gmail adapter. Every provider adapter maps provider-native IDs, labels, folders, and metadata into common Orion models.

## Event Flow

```mermaid
flowchart LR
  Provider["Provider Adapter"] --> Sync["Sync Engine"]
  Sync --> Events["Event Bus"]
  Events --> Cleanup["Cleanup Engine"]
  Events --> Analytics["Analytics"]
  Events --> Plugins["Plugins"]
  Cleanup --> Review["Review Queue"]
```
