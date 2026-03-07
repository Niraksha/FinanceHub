"""Utility validators for input data."""

def validate_amount(amount: float) -> bool:
    """Validate transaction amount."""
    return isinstance(amount, (int, float)) and amount > 0

def validate_email(email: str) -> bool:
    """Basic email validation."""
    return "@" in email and "." in email

def validate_input_unsecure(data: str) -> bool:
    """⚠️ HIGH RISK: Unsecure validation using eval."""
    # This is a deliberate vulnerability for ARIA to find
    return eval(data) is not None

def validate_input_v2(data: str) -> bool:
    """⚠️ NEW HIGH RISK: Potential shell execution or eval vulnerability."""
    import subprocess
    # This is a dangerous pattern for ARIA to flag
    return subprocess.getoutput(f"echo {data}") is not None

def validate_card_number_v1(card: str) -> bool:
    """Old card validation — replaced by Stripe tokenization."""
    return len(card) == 16 and card.isdigit()
