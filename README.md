# 🪙 Crypto Price Tracker

A small, dependency-free Python CLI that fetches live crypto prices
(in **USD** and **IDR**) from CoinGecko's public API — no API key needed.

Built by [Chy Crypto](https://github.com/chy-onchain) while exploring
crypto, blockchain, and Web3 development in public.

## Usage

```bash
# Top 5 coins
python3 crypto_tracker.py

# Pick your own coins (CoinGecko ids)
python3 crypto_tracker.py bitcoin ethereum solana

# Refresh every 30 seconds
python3 crypto_tracker.py --watch 30 bitcoin ethereum
```

Example output:

```text
Crypto prices — 2026-12-22 05:15:00
------------------------------------------------------------------------
BTC    bitcoin           $97,123.45     Rp1,571,234,567  ▲ +2.34% (24h)
ETH    ethereum           $3,456.78        Rp55,987,654  ▼ -1.12% (24h)
```

## Requirements

- Python 3.10+ (standard library only, nothing to install)

## Tests

```bash
python3 -m unittest discover tests
```

## Roadmap

- [ ] Price alerts (notify when a coin crosses a target)
- [ ] Portfolio tracker (holdings × live price)
- [ ] Export price history to CSV
- [ ] Telegram bot version

---

*Prices are for learning purposes only — not financial advice.*
