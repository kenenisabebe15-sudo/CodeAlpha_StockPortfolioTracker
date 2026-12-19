# CodeAlpha - Task 2: Stock Portfolio Tracker Pro

A menu-driven Python portfolio management tool that computes investment totals and portfolio allocation weights using hardcoded market prices, with dual `.csv` and `.txt` export support.

## Key Features
- **Hardcoded Price Lookup:** Maps major equity tickers (`AAPL`, `TSLA`, `GOOGL`, `MSFT`, `AMZN`, `NVDA`) to fixed market prices.
- **Portfolio Management:** Supports adding shares, aggregating duplicate entries, and removing holdings.
- **Allocation Analytics:** Calculates individual holding subtotals alongside percentage portfolio weight.
- **Dual File Export:** Generates timestamped `.csv` spreadsheets and formatted `.txt` summaries.

## Concepts Used
- Dictionaries for O(1) price lookups and holding aggregation
- Arithmetic calculations and formatted table alignment
- Built-in `csv` and `datetime` modules
- Structured exception handling (`try-except`)

## How to Run
```bash
git clone https://github.com/kenenisabebe15-sudo/CodeAlpha_StockPortfolioTracker.git
cd CodeAlpha_StockPortfolioTracker
python stock_tracker.py
```

