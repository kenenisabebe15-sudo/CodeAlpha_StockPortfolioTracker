import csv
from datetime import datetime

STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.50,
    "MSFT": 370.00,
    "AMZN": 145.25,
    "NVDA": 480.00
}

def display_market():
    print("\n--- AVAILABLE MARKET PRICES ---")
    for ticker, price in STOCK_PRICES.items():
        print(f"  {ticker:<6} : ${price:>8.2f}")
    print("-" * 31)

def add_stock(portfolio):
    display_market()
    ticker = input("Enter stock ticker symbol: ").upper().strip()
    if ticker not in STOCK_PRICES:
        print(f"⚠️ '{ticker}' is not listed in our price dictionary.")
        return

    try:
        qty = int(input(f"Enter number of shares for {ticker}: "))
        if qty <= 0:
            print("⚠️ Share quantity must be greater than 0.")
            return
    except ValueError:
        print("⚠️ Invalid input. Please enter a whole number.")
        return

    portfolio[ticker] = portfolio.get(ticker, 0) + qty
    print(f"✅ Portfolio updated: {portfolio[ticker]} shares of {ticker}.")

def remove_stock(portfolio):
    if not portfolio:
        print("⚠️ Your portfolio is currently empty.")
        return
    ticker = input("Enter ticker symbol to remove: ").upper().strip()
    if ticker in portfolio:
        del portfolio[ticker]
        print(f"🗑️ Removed {ticker} from portfolio.")
    else:
        print(f"⚠️ '{ticker}' is not in your portfolio.")

def view_summary(portfolio):
    if not portfolio:
        print("\n📭 Your portfolio is empty. Add stocks first!")
        return 0.0

    total_value = sum(STOCK_PRICES[t] * q for t, q in portfolio.items())

    print("\n" + "=" * 68)
    print(f"{'TICKER':<8} | {'SHARES':<8} | {'PRICE':<10} | {'SUBTOTAL':<12} | {'WEIGHT':<8}")
    print("=" * 68)

    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        subtotal = price * qty
        weight = (subtotal / total_value) * 100
        print(f"{ticker:<8} | {qty:<8} | ${price:<9.2f} | ${subtotal:<11.2f} | {weight:>6.1f}%")

    print("-" * 68)
    print(f"💰 TOTAL PORTFOLIO VALUE: ${total_value:,.2f}")
    print("=" * 68)
    return total_value

def export_report(portfolio):
    if not portfolio:
        print("⚠️ Nothing to export. Add stocks first.")
        return

    total_value = sum(STOCK_PRICES[t] * q for t, q in portfolio.items())
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    choice = input("Choose export format - (1) CSV, (2) TXT, (3) Both: ").strip()

    if choice in ["1", "3"]:
        csv_name = f"portfolio_{timestamp}.csv"
        with open(csv_name, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Ticker", "Shares", "Price_USD", "Subtotal_USD", "Allocation_Pct"])
            for ticker, qty in portfolio.items():
                price = STOCK_PRICES[ticker]
                sub = price * qty
                pct = round((sub / total_value) * 100, 2)
                writer.writerow([ticker, qty, price, sub, f"{pct}%"])
            writer.writerow(["TOTAL", "", "", total_value, "100%"])
        print(f"📁 Saved CSV report: {csv_name}")

    if choice in ["2", "3"]:
        txt_name = f"portfolio_{timestamp}.txt"
        with open(txt_name, "w", encoding="utf-8") as f:
            f.write(f"STOCK PORTFOLIO REPORT ({datetime.now().strftime('%Y-%m-%d %H:%M')})\n")
            f.write("=" * 55 + "\n")
            for ticker, qty in portfolio.items():
                price = STOCK_PRICES[ticker]
                sub = price * qty
                f.write(f"{ticker:<6} | Qty: {qty:<5} | Price: ${price:<8.2f} | Value: ${sub:.2f}\n")
            f.write("=" * 55 + "\n")
            f.write(f"TOTAL INVESTMENT VALUE: ${total_value:,.2f}\n")
        print(f"📄 Saved TXT report: {txt_name}")

def main():
    portfolio = {}
    print("=" * 50)
    print("📈 STOCK PORTFOLIO TRACKER PRO 📈")
    print("=" * 50)

    while True:
        print("\nMenu Options:")
        print("  1. Add / Buy Stock")
        print("  2. Remove Stock")
        print("  3. View Portfolio Summary & Allocation")
        print("  4. Export Report (.CSV / .TXT)")
        print("  5. Exit")

        choice = input("\nSelect an option (1-5): ").strip()
        if choice == "1":
            add_stock(portfolio)
        elif choice == "2":
            remove_stock(portfolio)
        elif choice == "3":
            view_summary(portfolio)
        elif choice == "4":
            export_report(portfolio)
        elif choice == "5":
            print("Exiting Portfolio Tracker. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Enter a number from 1 to 5.")

if __name__ == "__main__":
    main()

