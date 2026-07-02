import time

from binance.enums import *
from binance.exceptions import BinanceAPIException
from requests.exceptions import ConnectionError

from bot.client import client
from bot.logging_config import logger


def get_order_details(symbol, order_id):
    """
    Fetch latest order details from Binance Futures.
    """
    try:
        time.sleep(1)

        order = client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )

        return order

    except Exception as e:
        logger.warning(f"Unable to fetch latest order details: {e}")
        return None


def place_market_order(symbol, side, quantity):

    try:

        logger.info("=" * 60)
        logger.info("MARKET ORDER REQUEST")
        logger.info(f"Symbol   : {symbol}")
        logger.info(f"Side     : {side}")
        logger.info(f"Quantity : {quantity}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_MARKET,
            quantity=quantity
        )

        order = get_order_details(symbol, response["orderId"])

        if order:
            response.update(order)

        logger.info("MARKET ORDER SUCCESS")
        logger.info(f"Order ID      : {response.get('orderId')}")
        logger.info(f"Status        : {response.get('status')}")
        logger.info(f"Executed Qty  : {response.get('executedQty')}")
        logger.info(f"Average Price : {response.get('avgPrice')}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        raise

    except ConnectionError:
        logger.error("Network Error")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):

    try:

        logger.info("=" * 60)
        logger.info("LIMIT ORDER REQUEST")
        logger.info(f"Symbol   : {symbol}")
        logger.info(f"Side     : {side}")
        logger.info(f"Quantity : {quantity}")
        logger.info(f"Price    : {price}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC
        )

        order = get_order_details(symbol, response["orderId"])

        if order:
            response.update(order)

        logger.info("LIMIT ORDER SUCCESS")
        logger.info(f"Order ID      : {response.get('orderId')}")
        logger.info(f"Status        : {response.get('status')}")
        logger.info(f"Executed Qty  : {response.get('executedQty')}")
        logger.info(f"Average Price : {response.get('avgPrice')}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        raise

    except ConnectionError:
        logger.error("Network Error")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise