# Binance Futures Testnet Trading Bot

## 📌 Overview

This project is a CLI-based Python application that allows users to place MARKET and LIMIT orders on Binance Futures Testnet.

It demonstrates API integration, input validation, logging, and modular code structure.

---

## 🚀 Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL
* CLI input using argparse
* Input validation
* Logging of requests, responses, and errors
* Error handling for API failures

---

## 🛠️ Tech Stack

* Python 3
* python-binance
* argparse
* logging
* python-dotenv

---

## ⚙️ Setup Instructions

### 1. Clone the repository

git clone <your-repo-link>
cd trading_bot

### 2. Create virtual environment

python -m venv venv
venv\Scripts\activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Add API keys

Create a `.env` file in root:

API_KEY=your_api_key
API_SECRET=your_secret_key

---

## ▶️ Usage

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000

---

## 📄 Logging

Logs are stored in `bot.log`:

* Order request
* Order response
* Errors

---

## ⚠️ Assumptions

* Uses Binance Futures Testnet
* Only MARKET and LIMIT orders are supported
* Requires valid API credentials

---

## 📌 Notes

* `.env` file is excluded for security
* `venv` is excluded from repository
* Designed with modular architecture for scalability
