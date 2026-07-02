# PrimeTradeBot

A Python CLI Trading Bot for Binance USDT-M Futures Testnet.

## Features

- Place MARKET Orders
- Place LIMIT Orders
- BUY and SELL support
- Input Validation
- Logging
- Error Handling
- Binance Futures Testnet

---

## Project Structure

```
PrimeTradeBot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

---


## Installation

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file

```text
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
```

---

## Run Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## Run Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

---

## Assumptions

- Binance USDT-M Futures Testnet account is configured.
- API keys are valid.
- User has sufficient test balance.

---

## Logging

All requests, responses and errors are stored in

```
logs/trading.log
```
## Output

## Example Output

### Market Order

```text
========== ORDER REQUEST ==========

Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001

========== ORDER RESPONSE ==========

Order ID      : 18424112867
Status        : NEW
Executed Qty  : 0.0000
Average Price : N/A

Order Placed Successfully
```