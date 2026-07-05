from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from dataclasses import dataclass
from datetime import datetime

from orion.domain.email import EmailMessage


@dataclass(frozen=True)
class SyncCursor:
    value: str | None = None
    updated_at: datetime | None = None


@dataclass(frozen=True)
class SyncBatch:
    messages: tuple[EmailMessage, ...]
    next_cursor: SyncCursor
    has_more: bool


class MailProvider(ABC):
    """Provider contract implemented by Gmail, Outlook, IMAP, and future adapters."""

    provider_name: str

    @abstractmethod
    async def verify_connection(self) -> bool:
        """Return whether the stored credentials can access the provider."""

    @abstractmethod
    async def sync(self, cursor: SyncCursor | None = None) -> AsyncIterator[SyncBatch]:
        """Yield incremental message batches from the provider."""

    @abstractmethod
    async def get_message(self, provider_message_id: str) -> EmailMessage:
        """Fetch one message by its provider-native identifier."""
