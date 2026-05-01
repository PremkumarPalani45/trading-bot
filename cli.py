import argparse
import logging
from bot.client import BinanceClient
from bot.orders import create_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

        client = BinanceClient()

        print("\n📌 Order Request:")
        print(vars(args))

        response = create_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n✅ Order Success")
        print(response)

        logging.info(f"Order request: {vars(args)}")
        logging.info(f"Order response: {response}")

    except Exception as e:
        print("\n❌ Error:", e)
        logging.error(str(e))

if __name__ == "__main__":
    main()