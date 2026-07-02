import os

from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException

from bot.logging_config import logger

# Load environment variables
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

try:
    client = Client(API_KEY, API_SECRET)

    # Binance Futures Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    logger.info("Connected to Binance Futures Testnet successfully.")

except BinanceAPIException as e:
    logger.error(f"Binance API Error: {e}")
    raise

except Exception as e:
    logger.error(f"Connection Error: {e}")
    raise