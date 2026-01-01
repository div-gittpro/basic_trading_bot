Binance Futures Testnet Trading Bot
Overview

This project is a Python-based CLI trading bot built for Binance USDT-M Futures Testnet.
It allows users to place different types of futures orders using the official Binance API, with proper input validation, logging, and error handling.

The bot is designed to be simple, modular, and easily deployable on any local machine or cloud server.

Features

✅ Binance Futures Testnet (Demo Trading) support

✅ Market orders

✅ Limit orders

✅ Stop-Limit orders (Advanced)

✅ TWAP (Time-Weighted Average Price) strategy (Advanced)

✅ Supports BUY and SELL sides

✅ Command-Line Interface (CLI) with interactive menu

✅ Input validation and structured logging

✅ Error handling for API and user input

Tech Stack

Language: Python

Library: python-binance

API: Binance Futures Testnet (USDT-M)

Project Structure
basic_trading_bot/
│
├── bot.py               # Main trading bot logic
├── validator.py         # Input validation
├── logger.py            # Logging configuration
├── test_connection.py   # API connectivity test
├── bot.log              # Log file (generated at runtime)
└── README.md

Prerequisites

Python 3.9+

Binance Futures Demo Trading API credentials

Internet connection

Installation

Clone the repository:

git clone <your-repo-url>
cd basic_trading_bot


Install dependencies:

pip install python-binance

API Key Setup (Testnet)

Go to Binance → Demo Trading → Futures

Create a System Generated API Key

Copy:

API Key

Secret Key

⚠️ Use Demo Trading / Testnet keys only. Do not use real funds.

Configure API Keys
Option 1 (Recommended): Environment Variables

Windows (PowerShell):

setx BINANCE_API_KEY "your_api_key"
setx BINANCE_API_SECRET "your_api_secret"


Linux / macOS:

export BINANCE_API_KEY="your_api_key"
export BINANCE_API_SECRET="your_api_secret"


Update bot.py to read from environment variables:

import os
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

Testing API Connection

Before placing orders, verify API connectivity:

python test_connection.py


Expected output:

{}


This confirms successful connection to Binance Futures Testnet.

Running the Trading Bot

Start the bot using:

python bot.py


You will see an interactive CLI menu:

1. Market Order
2. Limit Order
3. Stop-Limit Order
4. TWAP Order


Follow the prompts to place orders.

Example Commands (Behind the Scenes)

Market Order:

Buy BTCUSDT at current market price


Limit Order:

Sell BTCUSDT at a fixed price


Stop-Limit Order:

Trigger a limit order once stop price is reached


TWAP Order:

Split a large order into smaller market orders over time

Logging

All actions are logged in bot.log, including:

Order placement

API responses

Validation errors

Exceptions

This helps in debugging and auditing.

Deployment

The bot is designed to be deployed on:

Any Linux cloud server (AWS / Azure / GCP)

Local machine

Virtual Machine

Deployment simply requires:

Python

API keys as environment variables

Running python bot.py

Known Testnet Limitations

Binance Demo/Testnet UI may not always display executed orders

API responses and logs are considered the source of truth

{} responses are normal in demo trading

Disclaimer

This project is for educational and testing purposes only.
It uses Binance Futures Testnet and does not involve real money.

Author

Developed as part of a Python Developer Internship Application Task.
