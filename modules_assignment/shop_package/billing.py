def calculate_total(items):
    """Calculate total bill"""
    return sum(items)

def apply_tax(amount):
    """Apply 5% tax"""
    return amount + (amount * 0.05)