"""Formatting utilities for display."""

def format_currency(amount: float) -> str:
    """Format amount as USD currency."""
    return f"${amount:,.2f}"

def format_date(dt) -> str:
    """Format datetime for API response."""
    return dt.strftime("%Y-%m-%d %H:%M:%S") if dt else "N/A"
