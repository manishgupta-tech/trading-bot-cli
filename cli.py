import argparse
import logging
from simple_client import place_order

# Logging setup
logging.basicConfig(
    filename="trading.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    if args.type == "LIMIT" and args.price is None:
        raise ValueError("Price required for LIMIT order")

    print("\n📌 Order Request:")
    print(vars(args))

    response = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\n✅ Order Response:")
    print(response)

    logging.info(f"SUCCESS: {response}")

except Exception as e:
    print("\n❌ ERROR:", str(e))
    logging.error(f"FAILED: {str(e)}")