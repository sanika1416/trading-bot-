from bot.client import BinanceFuturesClient
from logging_config import logger


class OrderService:
    def __init__(self, client: BinanceFuturesClient):
        self.client = client

    def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict:
        params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"Creating {order_type} {side} order for {quantity} {symbol}")
        return self.client.place_order(**params)
