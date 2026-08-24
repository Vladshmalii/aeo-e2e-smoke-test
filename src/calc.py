"""AEO E2E core calculation module."""

def calculate_tax(amount: float, rate: float = 0.20) -> float:
    """Calculate tax for an amount with the given rate (default 20%)."""
    if amount < 0 or rate < 0:
        raise ValueError("Amount and rate must be non-negative")
    return round(amount * rate, 2)
