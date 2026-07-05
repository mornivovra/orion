from orion.cleanup.classifier import CleanupCategory, RuleBasedCleanupClassifier
from orion.domain.email import EmailAddress, EmailMessage


def make_message(subject: str, snippet: str | None = None) -> EmailMessage:
    return EmailMessage(
        provider="test",
        account_id="acct_1",
        provider_message_id="msg_1",
        subject=subject,
        snippet=snippet,
        sender=EmailAddress(address="sender@example.com"),
    )


def test_classifier_explains_invoice_recommendation() -> None:
    message = make_message("Invoice for July")

    recommendation = RuleBasedCleanupClassifier().classify(message)

    assert recommendation.category == CleanupCategory.invoices
    assert recommendation.requires_approval is True
    assert recommendation.reason
    assert recommendation.evidence == ["Invoice for July"]


def test_classifier_detects_newsletter_unsubscribe_signal() -> None:
    message = make_message("Weekly update", "Click here to unsubscribe from this newsletter.")

    recommendation = RuleBasedCleanupClassifier().classify(message)

    assert recommendation.category == CleanupCategory.newsletters
    assert recommendation.confidence > 0.8
