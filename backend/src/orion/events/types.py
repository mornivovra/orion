from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class EventType(StrEnum):
    email_received = "EmailReceived"
    email_updated = "EmailUpdated"
    email_deleted = "EmailDeleted"
    attachment_indexed = "AttachmentIndexed"
    rule_matched = "RuleMatched"
    classification_completed = "ClassificationCompleted"
    cleanup_suggested = "CleanupSuggested"
    cleanup_approved = "CleanupApproved"
    provider_connected = "ProviderConnected"
    provider_disconnected = "ProviderDisconnected"
    notification_sent = "NotificationSent"
    ai_completed = "AICompleted"
    analytics_updated = "AnalyticsUpdated"


class DomainEvent(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    type: EventType
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    account_id: str | None = None
    aggregate_id: str | None = None
    payload: dict[str, object] = Field(default_factory=dict)
