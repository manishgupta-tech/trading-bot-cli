# 🚀 Binance Futures Trading Bot (Testnet / Simulation)

## 📌 Overview

This project is a simplified trading bot built in Python that supports placing MARKET and LIMIT orders using a CLI interface.

The application follows a clean and modular architecture with:

* API/client layer
* Order execution logic
* Input validation
* Logging system

---

## ⚙️ Features

* Place **MARKET** and **LIMIT** orders
* Supports both **BUY** and **SELL**
* CLI-based input using argparse
* Structured project design (separation of concerns)
* Logging of operations (success & errors)
* Proper error handling and validation

---

## 🧠 Architecture

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── simple_client.py
├── trading.log
├── requirements.txt
├── README.md
└── .env (optional)

---

## 🚧 Note (Important)

Due to Binance Testnet API limitations (API key requires verification/deposit), the API interaction is simulated.

However, the system is fully structured and ready to integrate with real Binance APIs by replacing the client layer.

---

## 🛠️ Setup

1. Navigate to project folder

2. Install dependencies
   pip install -r requirements.txt

---

## ▶️ How to Run

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

---

## 📤 Example Output

Order Request:
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}

Order Response:
{'symbol': 'BTCUSDT', 'status': 'FILLED', 'orderId': 123456}

---

## 📝 Logging

All operations are logged in:
trading.log

Includes:

* Order requests
* Order responses
* Errors (if any)

---

## 📦 requirements.txt

requests
python-dotenv

---

## 🔮 Future Improvements

* Integrate real Binance Futures API
* Add Stop-Loss / Take-Profit orders
* Add real-time updates (WebSockets)
* Add UI dashboard
* Add AI-based trading strategies

---

## 👨‍💻 Author

Manish Gupta

---

## ✅ Summary

This project demonstrates:

* Backend system design
* CLI-based application development
* Logging and error handling
* Scalable architecture for real API integration
