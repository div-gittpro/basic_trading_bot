def validate_symbol(symbol):
    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT-M futures symbols are allowed")

def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

def validate_price(price):
    if price <= 0:
        raise ValueError("Price must be greater than zero")
