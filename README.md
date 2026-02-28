# Binance Futures Testnet Trading Bot

A CLI tool for placing MARKET and LIMIT orders on the Binance Futures USDT-M Testnet.

## Prerequisites

- Python 3.10+
- [Binance Futures Testnet](https://testnet.binancefuture.com) API key and secret

## Setup

```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env from the template and fill in your credentials
cp .env.example .env
```

## Usage

```bash
# Market order — buy 0.001 BTC
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Limit order — sell 0.001 BTC at $60,000
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

### CLI Arguments

| Argument     | Required | Description                              |
|--------------|----------|------------------------------------------|
| `--symbol`   | Yes      | Trading pair (e.g. `BTCUSDT`)            |
| `--side`     | Yes      | `BUY` or `SELL`                          |
| `--type`     | Yes      | `MARKET` or `LIMIT`                      |
| `--quantity` | Yes      | Order quantity                           |
| `--price`    | LIMIT    | Required for LIMIT orders                |

## Logs

All API calls and errors are logged to `logs/trading.log`.

## Assumptions

- Uses Binance Futures USDT-M **Testnet** only
- Only MARKET and LIMIT order types are supported
- No position mode switching implemented
