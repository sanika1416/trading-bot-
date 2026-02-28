import argparse
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import (
    validate_credentials,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
)
from logging_config import logger

load_dotenv()


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        api_key, api_secret = validate_credentials(
            os.getenv("BINANCE_API_KEY"),
            os.getenv("BINANCE_API_SECRET"),
        )

        client = BinanceFuturesClient(api_key, api_secret)
        service = OrderService(client)

        print("\n===== ORDER REQUEST =====")
        print(f"  Symbol:   {args.symbol.upper()}")
        print(f"  Side:     {side}")
        print(f"  Type:     {order_type}")
        print(f"  Quantity: {quantity}")
        if price is not None:
            print(f"  Price:    {price}")

        response = service.create_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print("\n===== ORDER RESPONSE =====")
        print(f"  Order ID:     {response.get('orderId')}")
        print(f"  Status:       {response.get('status')}")
        print(f"  Executed Qty: {response.get('executedQty')}")
        print(f"  Avg Price:    {response.get('avgPrice', 'N/A')}")
        print("\nOrder placed successfully!")

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        print(f"\nValidation error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Order failed: {e}")
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
