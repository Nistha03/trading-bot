# Trading Bot CLI (Binance Futures Testnet Simulation)

## 📌 Overview

This project is a simplified trading bot built in Python that places MARKET and LIMIT orders using a command-line interface (CLI).

Due to testnet access limitations, a mock trading system is used to simulate Binance Futures Testnet behavior while maintaining a production-ready architecture.

---

## ⚙️ Features

* Place MARKET and LIMIT orders
* Supports BUY and SELL operations
* CLI-based user input
* Input validation
* Logging of requests, responses, and errors
* Modular and clean code structure

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # API client (prepared for real integration)
│   ├── orders.py          # Order execution logic (mock implementation)
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging setup
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
├── bot.log                # Log file (generated after execution)
```

---

## 🚀 Setup Instructions

1. Clone or download the project

2. Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 🔹 Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 🔹 Limit Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

## 📄 Output

The CLI prints:

* Order request summary
* Order response (orderId, status, executedQty, avgPrice)

---

## 🧾 Logging

All activity is logged in:

```
bot.log
```

Includes:

* API requests (simulated)
* Responses
* Errors (if any)

---

## ⚠️ Note

This project uses a mock trading implementation due to Binance Testnet access limitations.
However, the architecture is designed to easily integrate with real Binance APIs.

---

## ✅ Evaluation Criteria Covered

* Clean modular structure
* CLI-based input handling
* Market & Limit order support
* Logging and error handling
* Readable and maintainable code

---

## 👨‍💻 Author

Nistha Srivastava# Trading Bot CLI (Binance Futures Testnet Simulation)

## 📌 Overview

This project is a simplified trading bot built in Python that places MARKET and LIMIT orders using a command-line interface (CLI).

Due to testnet access limitations, a mock trading system is used to simulate Binance Futures Testnet behavior while maintaining a production-ready architecture.

---

## ⚙️ Features

* Place MARKET and LIMIT orders
* Supports BUY and SELL operations
* CLI-based user input
* Input validation
* Logging of requests, responses, and errors
* Modular and clean code structure

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # API client (prepared for real integration)
│   ├── orders.py          # Order execution logic (mock implementation)
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging setup
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
├── bot.log                # Log file (generated after execution)
```

---

## 🚀 Setup Instructions

1. Clone or download the project

2. Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 🔹 Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 🔹 Limit Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

## 📄 Output

The CLI prints:

* Order request summary
* Order response (orderId, status, executedQty, avgPrice)

---

## 🧾 Logging

All activity is logged in:

```
bot.log
```

Includes:

* API requests (simulated)
* Responses
* Errors (if any)

---

## ⚠️ Note

This project uses a mock trading implementation due to Binance Testnet access limitations.
However, the architecture is designed to easily integrate with real Binance APIs.

---

## ✅ Evaluation Criteria Covered

* Clean modular structure
* CLI-based input handling
* Market & Limit order support
* Logging and error handling
* Readable and maintainable code

---

## 👨‍💻 Author

Nistha Srivastava

