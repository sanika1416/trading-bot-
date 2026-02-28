VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT")


def validate_side(side: str) -> str:
    normalized = side.upper()
    if normalized not in VALID_SIDES:
        raise ValueError(f"Side must be one of {VALID_SIDES}, got '{side}'")
    return normalized


def validate_order_type(order_type: str) -> str:
    normalized = order_type.upper()
    if normalized not in VALID_ORDER_TYPES:
        raise ValueError(f"Order type must be one of {VALID_ORDER_TYPES}, got '{order_type}'")
    return normalized


def validate_quantity(qty: float) -> float:
    if qty <= 0:
        raise ValueError(f"Quantity must be greater than 0, got {qty}")
    return qty


def validate_price(price: float | None, order_type: str) -> float | None:
    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT orders")
    if price is not None and price <= 0:
        raise ValueError(f"Price must be greater than 0, got {price}")
    return price


def validate_credentials(api_key: str | None, api_secret: str | None) -> tuple[str, str]:
    if not api_key or not api_secret:
        raise ValueError(
            "BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env file"
        )
    return api_key, api_secret
