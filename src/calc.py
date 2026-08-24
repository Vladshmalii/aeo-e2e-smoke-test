"""AEO E2E core calculation module."""

def calculate_tax(amount: float, rate: float = 0.20) -> float:
    """Calculate tax for an amount with the given rate (default 20%)."""
    if amount < 0 or rate < 0:
        raise ValueError("Amount and rate must be non-negative")
    return round(amount * rate, 2)


def calculate_gross_total(net_amount: float, tax_rate: float = 0.20, discount: float = 0.0) -> dict:
    """Calculate gross total including tax after applying any discount."""
    if net_amount < 0 or tax_rate < 0 or discount < 0:
        raise ValueError("Net amount, tax rate, and discount must be non-negative")
    if discount > net_amount:
        raise ValueError("Discount cannot exceed net amount")
    discounted_net = round(net_amount - discount, 2)
    tax = calculate_tax(discounted_net, tax_rate)
    gross = round(discounted_net + tax, 2)
    return {
        "net_amount": net_amount,
        "discount": discount,
        "taxable_amount": discounted_net,
        "tax": tax,
        "gross_total": gross,
    }
