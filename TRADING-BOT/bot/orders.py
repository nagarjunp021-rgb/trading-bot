import logging
from bot.client import get_client
from bot.validators import validate_order

def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()

    validate_order(side, order_type, quantity, price)

    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        else:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logging.info(f"Order Success: {order}")
        return order

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        raise