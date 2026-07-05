from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, EmailStr, Field


class MessageFlag(StrEnum):
    seen = "seen"
    starred = "starred"
    archived = "archived"
    deleted = "deleted"
    spam = "spam"


class EmailAddress(BaseModel):
    address: EmailStr
    name: str | None = None


class AttachmentMetadata(BaseModel):
    provider_attachment_id: str
    filename: str
    content_type: str | None = None
    size_bytes: int = Field(ge=0)
    sha256: str | None = None


class EmailMessage(BaseModel):
    provider: str
    account_id: str
    provider_message_id: str
    thread_id: str | None = None
    subject: str
    sender: EmailAddress
    recipients: list[EmailAddress] = Field(default_factory=list)
    received_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    snippet: str | None = None
    labels: set[str] = Field(default_factory=set)
    flags: set[MessageFlag] = Field(default_factory=set)
    attachments: list[AttachmentMetadata] = Field(default_factory=list)

    @property
    def global_id(self) -> str:
        return f"{self.provider}:{self.account_id}:{self.provider_message_id}"
