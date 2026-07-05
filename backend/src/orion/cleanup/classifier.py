from enum import StrEnum

from pydantic import BaseModel, Field

from orion.domain.email import EmailMessage, MessageFlag


class CleanupCategory(StrEnum):
    promotions = "promotions"
    spam = "spam"
    newsletters = "newsletters"
    receipts = "receipts"
    invoices = "invoices"
    bills = "bills"
    travel = "travel"
    finance = "finance"
    family = "family"
    social = "social"
    marketing = "marketing"
    bulk_mail = "bulk_mail"
    unknown = "unknown"


class CleanupRecommendation(BaseModel):
    message_id: str
    category: CleanupCategory
    confidence: float = Field(ge=0, le=1)
    reason: str
    evidence: list[str] = Field(default_factory=list)
    requires_approval: bool = True


class RuleBasedCleanupClassifier:
    """Baseline classifier that is explainable and safe by default."""

    def classify(self, message: EmailMessage) -> CleanupRecommendation:
        subject = message.subject.lower()
        labels = {label.lower() for label in message.labels}

        if MessageFlag.spam in message.flags or "spam" in labels:
            return self._recommend(
                message,
                CleanupCategory.spam,
                0.95,
                "Provider marked this message as spam.",
            )
        if "unsubscribe" in (message.snippet or "").lower():
            return self._recommend(
                message,
                CleanupCategory.newsletters,
                0.82,
                "Message snippet includes an unsubscribe signal.",
            )
        if any(term in subject for term in ("invoice", "receipt")):
            category = (
                CleanupCategory.invoices
                if "invoice" in subject
                else CleanupCategory.receipts
            )
            return self._recommend(
                message,
                category,
                0.78,
                "Subject contains a financial document keyword.",
            )
        if any(term in subject for term in ("sale", "deal", "offer", "promo")):
            return self._recommend(
                message,
                CleanupCategory.promotions,
                0.74,
                "Subject looks promotional.",
            )
        return self._recommend(
            message,
            CleanupCategory.unknown,
            0.25,
            "No strong cleanup signal found.",
        )

    def _recommend(
        self,
        message: EmailMessage,
        category: CleanupCategory,
        confidence: float,
        reason: str,
    ) -> CleanupRecommendation:
        return CleanupRecommendation(
            message_id=message.global_id,
            category=category,
            confidence=confidence,
            reason=reason,
            evidence=[message.subject],
        )
