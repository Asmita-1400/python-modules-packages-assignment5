def apply_discount(price, percent):
    """Apply percentage discount"""
    return price - (price * percent / 100)

def flat_discount(price):
    """Apply flat discount of 50"""
    return price - 50