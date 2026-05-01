import time
import random

def place_order(symbol, side, order_type, quantity, price=None):
    # Simulated delay
    time.sleep(1)

    # Fake realistic response
    return {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "status": "FILLED",
        "orderId": random.randint(100000, 999999),
        "executedQty": quantity,
        "avgPrice": price if price else "market_price"
    }