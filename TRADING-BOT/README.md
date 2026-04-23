# 📊 Trading Bot

A Python-based cryptocurrency trading bot for Binance Futures with both CLI and web UI interfaces. Place market and limit orders programmatically with built-in validation and logging.

## 🚀 Features

- **Binance Futures Integration** — Trade on Binance Futures testnet
- **Dual Interfaces**:
  - CLI interface for command-line trading
  - Web UI (Flask) for browser-based order placement
- **Order Types**:
  - Market orders (immediate execution)
  - Limit orders (GTC - Good Till Canceled)
- **Order Validation** — Built-in validation for symbols, quantities, prices, and order types
- **Comprehensive Logging** — All trades and errors logged to `logs/` directory
- **Testnet Safe** — Runs on Binance testnet for risk-free testing

## 📋 Prerequisites

- Python 3.8+
- Binance testnet API credentials (get them [here](https://testnet.binancefuture.com/))

## 🔧 Installation

1. **Clone or download this repository**
   ```bash
   cd TRADING-BOT

2.Create a virtual environment
python -m venv venv
.\venv\Scripts\Activate  # Windows
source venv/bin/activate  # macOS/Linux

3.Install dependencies
python -m pip install flask python-binance python-dotenv

4.Create .env file in the project root:
API_KEY=your_binance_testnet_api_key
API_SECRET=your_binance_testnet_api_secret

📖 Usage
CLI Interface
Run the CLI to place orders interactively:
python cli.py

The CLI will prompt you for:

Symbol — Trading pair (e.g., BTCUSDT, ETHUSDT)
Side — BUY or SELL
Order Type — MARKET or LIMIT
Quantity — Amount to trade
Price — (Required for LIMIT orders only)

Web UI
Run the Flask web server:
python app.py

Then open your browser to http://localhost:5000 and fill the form to place orders.

📁 Project Structure
TRADING-BOT/
├── cli.py                 # CLI interface for trading
├── app.py                 # Flask web server
├── README.md              # This file
├── requirments.txt        # Python dependencies
├── .env                   # API credentials (not in repo)
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client initialization
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
├── templates/
│   └── index.html         # Web UI form
└── logs/
    └── (trading logs stored here)


⚙️ Configuration
API Credentials
Create a .env file in the project root with your Binance testnet credentials:
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here

Never commit .env to version control.

Binance Testnet
The bot is configured to use Binance Futures testnet by default:

Testnet URL: https://testnet.binancefuture.com/fapi
Get testnet API keys: https://testnet.binancefuture.com/
To switch to mainnet, modify client.py and remove the testnet URL override (use at your own risk).

📝 Logging
All trading activity is logged to the logs directory. Each log file includes:

Successful order placements
Validation errors
API errors
Order details (symbol, side, type, quantity, price)
🛡️ Validation
The bot validates all inputs before placing orders:

Side — Must be BUY or SELL
Order Type — Must be MARKET or LIMIT
Quantity — Must be positive
Price — Required for LIMIT orders, must be positive
Invalid inputs will trigger error messages without executing orders.

🚨 Error Handling
Common errors and solutions:

Error, It's Cause and the Solution:
1. API key/secret invalid:
   Cause: Wrong credentials in .env
   Solution: Verify API keys on Binance testnet

2. Application Control policy blocked pip
   Cause: Windows security policy
   Solution: Run PowerShell as admin or use python -m pip install

3.  Module not found
    Cause: Missing dependencies
    Solution: Run python -m pip install -r requirments.txt

4. Price required for LIMIT order
   Cause: Missing price field
   Solution: Provide price for limit orders

🔐 Security Notes
⚠️ Never share your API keys — Keep .env file private
⚠️ Use testnet first — Always test on testnet before using mainnet
⚠️ Limit API key permissions — Enable only the permissions needed for trading
⚠️ Set IP whitelist — Restrict API access to your IP on Binance

📦 Dependencies
flask — Web framework for UI
python-binance — Binance API client
python-dotenv — Environment variable management

Install all dependencies:
pip install -r requirments.txt

🐛 Troubleshooting
pip.exe blocked by Application Control policy:
python -m pip install flask python-binance python-dotenv

Module import errors:
pip install --upgrade python-binance

Orders not executing:
Verify API credentials in .env
Check Binance testnet account has sufficient balance
Review logs in logs directory

📚 API Reference
place_order(symbol, side, order_type, quantity, price=None)
Place a trade order.

Parameters:

symbol (str) — Trading pair (e.g., "BTCUSDT")
side (str) — "BUY" or "SELL"
order_type (str) — "MARKET" or "LIMIT"
quantity (float) — Order quantity
price (float, optional) — Required for LIMIT orders
Returns: Order response from Binance API

Example:
from bot.orders import place_order

order = place_order(
    symbol="BTCUSDT",
    side="BUY",
    order_type="MARKET",
    quantity=0.01
)
print(order)

📞 Support & Contribution
For issues or improvements:

Check the logs in logs for error details
Verify API credentials and permissions
Test on Binance testnet first
⚖️ Disclaimer
This bot is for educational purposes. Use at your own risk. Always test on testnet before using mainnet with real funds.

📄 License
Feel free to use and modify for personal use.

Happy trading! 🚀

Claude Haiku 4.5 • 1x
python cli.py