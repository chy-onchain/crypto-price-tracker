#!/usr/bin/env python3
"""Crypto Price Tracker — a small, dependency-free CLI by Chy Crypto.

Fetches live prices from CoinGecko's public API (no API key needed)
and prints them in USD and IDR.

Examples:
    python3 crypto_tracker.py
    python3 crypto_tracker.py bitcoin ethereum solana
    python3 crypto_tracker.py --watch 30 bitcoin
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

API_URL = "https://api.coingecko.com/api/v3/simple/price"
DEFAULT_COINS = ["bitcoin", "ethereum", "solana", "binancecoin", "ripple"]
SYMBOLS = {
    "bitcoin": "BTC",
    "ethereum": "ETH",
    "solana": "SOL",
    "binancecoin": "BNB",
    "ripple": "XRP",
    "cardano": "ADA",
    "dogecoin": "DOGE",
    "polkadot": "DOT",
    "chainlink": "LINK",
    "polygon": "MATIC",
}


def fetch_prices(coins: list[str]) -> dict:
    """Return {coin_id: {"usd": ..., "idr": ..., "usd_24h_change": ...}}."""
    params = urllib.parse.urlencode(
        {
            "ids": ",".join(coins),
            "vs_currencies": "usd,idr",
            "include_24hr_change": "true",
        }
    )
    request = urllib.request.Request(
        f"{API_URL}?{params}",
        headers={"User-Agent": "chy-onchain/crypto-price-tracker"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.load(response)


def format_row(coin: str, data: dict) -> str:
    symbol = SYMBOLS.get(coin, coin.upper()[:5])
    usd = data.get("usd")
    idr = data.get("idr")
    change = data.get("usd_24h_change")
    arrow = "▲" if (change or 0) >= 0 else "▼"
    usd_text = f"${usd:,.2f}" if usd is not None else "-"
    idr_text = f"Rp{idr:,.0f}" if idr is not None else "-"
    change_text = f"{arrow} {change:+.2f}% (24h)" if change is not None else "-"
    return f"{symbol:<6} {coin:<14} {usd_text:>14}  {idr_text:>18}  {change_text}"


def print_prices(coins: list[str]) -> None:
    prices = fetch_prices(coins)
    print(f"\nCrypto prices — {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("-" * 72)
    for coin in coins:
        if coin in prices:
            print(format_row(coin, prices[coin]))
        else:
            print(f"{coin:<21} not found — check the CoinGecko coin id")
    print()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Track crypto prices in USD & IDR.")
    parser.add_argument(
        "coins",
        nargs="*",
        default=DEFAULT_COINS,
        help="CoinGecko coin ids, e.g. bitcoin ethereum solana (default: top 5)",
    )
    parser.add_argument(
        "--watch",
        type=int,
        metavar="SECONDS",
        help="Refresh every N seconds instead of running once",
    )
    args = parser.parse_args(argv)
    coins = [c.lower() for c in args.coins]

    try:
        while True:
            print_prices(coins)
            if not args.watch:
                return 0
            time.sleep(args.watch)
    except KeyboardInterrupt:
        print("Stopped.")
        return 0
    except urllib.error.URLError as exc:
        print(f"Could not reach CoinGecko: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
