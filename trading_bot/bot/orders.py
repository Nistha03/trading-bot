import logging
import random
import time

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        # simulate delay
        time.sleep(1)

        order = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "price": price,
            "orderId": random.randint(100000, 999999),
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else round(random.uniform(30000, 80000), 2)
        }

        logging.info(f"Order placed: {order}")
        return order

    except Exception as e:
        logging.error(f"Error placing order: {e}")
        raise