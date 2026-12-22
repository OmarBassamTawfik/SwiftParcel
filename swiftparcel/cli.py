import argparse
from swiftparcel.db import create_shipment
from decimal import Decimal, InvalidOperation
import sys
import psycopg

def positive_price(value):
    try:
        price = Decimal(value)
    except InvalidOperation:
        raise argparse.ArgumentTypeError(f"{value!r} is not a number")
    if not price.is_finite():
        raise argparse.ArgumentTypeError(f"{value!r} is not a finite number")
    if price < 0:
        raise argparse.ArgumentTypeError("price must be 0 or more")
    return price

def positive_int(value):
    try:
        items = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{value!r} is not a whole number")
    if items < 1:
        raise argparse.ArgumentTypeError("items must be 1 or more")
    return items

def main():
    parser = argparse.ArgumentParser(prog="swiftparcel")
    subparsers = parser.add_subparsers(dest="command", required=True)

    create = subparsers.add_parser("create", help="Create a shipment")
    create.add_argument("--city", required=True)
    create.add_argument("--sender-first", required=True)
    create.add_argument("--sender-last", required=True)
    create.add_argument("--sender-phone", required=True)
    create.add_argument("--receiver-first", required=True)
    create.add_argument("--receiver-last", required=True)
    create.add_argument("--receiver-phone", required=True)
    create.add_argument("--price", type=positive_price, required=True)
    create.add_argument("--items", type=positive_int, required=True)

    args = parser.parse_args()
    if args.command == "create":
        sender = (args.sender_first, args.sender_last, args.sender_phone)
        receiver = (args.receiver_first, args.receiver_last, args.receiver_phone)
        try:
            order_id = create_shipment(sender, receiver, args.city, args.price, args.items)
        except (psycopg.Error, RuntimeError) as e:
            print(f"Error: could not save shipment: {e}", file=sys.stderr)
            sys.exit(1)
        print(f"Created shipment {order_id}")

if __name__ == "__main__":
    main()