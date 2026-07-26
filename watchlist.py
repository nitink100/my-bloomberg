# Hardcoded for now (step 5 of the build plan moves this into a database).
# yfinance ticker rules: Indian NSE stocks/ETFs need a ".NS" suffix,
# crypto is "<COIN>-USD", currency pairs are "<FROM><TO>=X".

WATCHLIST = [
    {"name": "IBIT (iShares Bitcoin ETF)", "ticker": "IBIT", "category": "US"},
    {"name": "SanDisk", "ticker": "SNDK", "category": "US"},
    {"name": "Micron", "ticker": "MU", "category": "US"},
    {"name": "SPDR Gold Shares", "ticker": "GLD", "category": "US"},
    {"name": "Tata Capital", "ticker": "TATACAP.NS", "category": "India"},
    {"name": "Motherson", "ticker": "MOTHERSON.NS", "category": "India"},
    {"name": "Infosys", "ticker": "INFY.NS", "category": "India"},
    {"name": "Goldbees", "ticker": "GOLDBEES.NS", "category": "India"},
    {"name": "Silverbees", "ticker": "SILVERBEES.NS", "category": "India"},
    {"name": "Bitcoin", "ticker": "BTC-USD", "category": "Crypto"},
    {"name": "USD/INR", "ticker": "USDINR=X", "category": "Currency"},
]
