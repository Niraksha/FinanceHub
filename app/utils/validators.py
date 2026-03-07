"""Utility validators for input data."""

def validate_amount(amount: float) -> bool:
    """Validate transaction amount."""
    return isinstance(amount, (int, float)) and amount > 0

def validate_email(email: str) -> bool:
    """Basic email validation."""
    return "@" in email and "." in email

# ⚠️ DEAD CODE
def validate_card_number_v1(card: str) -> bool:
    """Old card validation — replaced by Stripe tokenization."""
    return len(card) == 16 and card.isdigit()
