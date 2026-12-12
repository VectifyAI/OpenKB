"""Validation for LLM-generated document descriptions."""

_META_REPLIES = frozenset(
    {
        "no change from previous output",
        "no changes from previous output",
    }
)


def validate_document_description(value: object) -> str:
    """Return a safe document description, or an empty string when invalid."""
    if not isinstance(value, str):
        return ""

    description = value.strip()
    normalized = description.casefold().rstrip(".!?")
    if not description or normalized in _META_REPLIES:
        return ""
    return description
