from binance.client import Client
from binance.exceptions import BinanceAPIException
from logging_config import logger

TESTNET_FUTURES_URL = "https://testnet.binancefuture.com/fapi"


class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = TESTNET_FUTURES_URL
        logger.info("Initialized Binance Futures Testnet client")

    def place_order(self, **kwargs) -> dict:
        try:
            logger.info(f"Placing order: {kwargs}")
            response = self.client.futures_create_order(**kwargs)
            logger.info(f"Order response: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Error [{e.status_code}]: {e.message}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise
