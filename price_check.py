"""Step 1 of the build plan: fetch live prices for the watchlist and print them.
Nothing rated yet, no news yet — just proving the data pipe works."""

import yfinance as yf

from watchlist import WATCHLIST


def fetch_quote(ticker_symbol):
    info = yf.Ticker(ticker_symbol).fast_info
    price = info["lastPrice"]
    prev_close = info["previousClose"]
    change_pct = (price - prev_close) / prev_close * 100
    return price, change_pct


def main():
    print(f"{'Name':<28}{'Ticker':<18}{'Price':>12}{'Change':>10}")
    print("-" * 68)
    for item in WATCHLIST:
        try:
            price, change_pct = fetch_quote(item["ticker"])
            arrow = "▲" if change_pct >= 0 else "▼"
            print(
                f"{item['name']:<28}{item['ticker']:<18}{price:>12,.2f}"
                f"{arrow}{abs(change_pct):>8.2f}%"
            )
        except Exception as e:
            print(f"{item['name']:<28}{item['ticker']:<18}{'ERROR':>12}  {e}")


if __name__ == "__main__":
    main()
