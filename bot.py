import sys
import time
from binance import Client
from binance.exceptions import BinanceAPIException
from logger import logger
from validator import (
    validate_symbol,
    validate_side,
    validate_quantity,
    validate_price
)

TESTNET_URL = "https://testnet.binancefuture.com"


class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = TESTNET_URL
        logger.info("BasicBot initialized using Binance Futures Testnet")

    # -------------------- MARKET ORDER --------------------
    def market_order(self, symbol, side, quantity):
        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)

        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Market order response: {order}")
            print("\nMarket Order Placed Successfully")
            print(order)
        except BinanceAPIException as e:
            logger.error(f"Market order failed: {e}")
            print("Error placing market order:", e)

    # -------------------- LIMIT ORDER --------------------
    def limit_order(self, symbol, side, quantity, price):
        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)
        validate_price(price)

        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logger.info(f"Limit order response: {order}")
            print("\nLimit Order Placed Successfully")
            print(order)
        except BinanceAPIException as e:
            logger.error(f"Limit order failed: {e}")
            print("Error placing limit order:", e)

    # -------------------- STOP-LIMIT ORDER (BONUS) --------------------
    def stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)
        validate_price(stop_price)
        validate_price(limit_price)

        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                stopPrice=stop_price,
                price=limit_price,
                timeInForce="GTC"
            )
            logger.info(f"Stop-Limit order response: {order}")
            print("\nStop-Limit Order Placed Successfully")
            print(order)
        except BinanceAPIException as e:
            logger.error(f"Stop-Limit order failed: {e}")
            print("Error placing stop-limit order:", e)

    # -------------------- TWAP ORDER (ADVANCED) --------------------
    def twap_order(self, symbol, side, total_quantity, parts, delay):
        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(total_quantity)

        chunk_qty = total_quantity / parts

        print(f"\nStarting TWAP order: {parts} parts, {delay}s delay")

        for i in range(parts):
            try:
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=round(chunk_qty, 6)
                )
                logger.info(f"TWAP chunk {i+1}/{parts} response: {order}")
                print(f"TWAP chunk {i+1}/{parts} executed")
                time.sleep(delay)
            except BinanceAPIException as e:
                logger.error(f"TWAP failed at chunk {i+1}: {e}")
                print("TWAP execution failed:", e)
                break


# -------------------- CLI INTERFACE (UI ENHANCEMENT) --------------------
if __name__ == "__main__":

    API_KEY = "YOUR_DEMO_API_KEY"
    API_SECRET = "YOUR_DEMO_API_SECRET"

    bot = BasicBot(API_KEY, API_SECRET)

    print("""
==============================
  BINANCE FUTURES TRADING BOT
==============================
1. Market Order
2. Limit Order
3. Stop-Limit Order
4. TWAP Order
""")

    choice = input("Select order type (1-4): ").strip()
    symbol = input("Symbol (e.g. BTCUSDT): ").upper()
    side = input("Side (BUY / SELL): ").upper()

    try:
        if choice == "1":
            qty = float(input("Quantity: "))
            bot.market_order(symbol, side, qty)

        elif choice == "2":
            qty = float(input("Quantity: "))
            price = float(input("Limit Price: "))
            bot.limit_order(symbol, side, qty, price)

        elif choice == "3":
            qty = float(input("Quantity: "))
            stop_price = float(input("Stop Price: "))
            limit_price = float(input("Limit Price: "))
            bot.stop_limit_order(symbol, side, qty, stop_price, limit_price)

        elif choice == "4":
            qty = float(input("Total Quantity: "))
            parts = int(input("Number of parts: "))
            delay = int(input("Delay between orders (seconds): "))
            bot.twap_order(symbol, side, qty, parts, delay)

        else:
            print("Invalid option selected")

    except ValueError as ve:
        logger.error(f"Validation error: {ve}")
        print("Input error:", ve)

    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print("Unexpected error occurred:", e)
