"""
Simple Stock Portfolio Tracker
Calculates total investment based on manually defined stock prices.
"""

# Define your stock prices here (symbol -> price per share)
STOCK_PRICES = {
    "AAPL": 189.50,
    "GOOGL": 175.20,
    "MSFT": 420.00,
    "AMZN": 185.75,
    "TSLA": 245.30,
}

# Define your portfolio (symbol -> number of shares)
PORTFOLIO = {
    "AAPL": 10,
    "GOOGL": 5,
    "MSFT": 8,
    "TSLA": 15,
}


def calculate_portfolio(portfolio: dict, prices: dict) -> list[dict]:
    """Calculate value of each holding."""
    holdings = []
    for symbol, shares in portfolio.items():
        price = prices.get(symbol)
        if price is None:
            print(f"Warning: No price found for {symbol}, skipping.")
            continue
        value = shares * price
        holdings.append({
            "symbol": symbol,
            "shares": shares,
            "price": price,
            "value": value,
        })
    return holdings


def display_portfolio(holdings: list[dict]) -> None:
    """Print a formatted portfolio summary."""
    print("\n" + "=" * 50)
    print(f"{'STOCK PORTFOLIO TRACKER':^50}")
    print("=" * 50)
    print(f"{'Symbol':<10} {'Shares':>8} {'Price':>12} {'Value':>12}")
    print("-" * 50)

    total = 0.0
    for h in holdings:
        print(f"{h['symbol']:<10} {h['shares']:>8} ${h['price']:>11.2f} ${h['value']:>11.2f}")
        total += h["value"]

    print("-" * 50)
    print(f"{'TOTAL INVESTMENT':>32}  ${total:>11.2f}")
    print("=" * 50 + "\n")


def add_holding(portfolio: dict, symbol: str, shares: int) -> None:
    """Add or update a holding in the portfolio."""
    symbol = symbol.upper()
    portfolio[symbol] = portfolio.get(symbol, 0) + shares
    print(f"Added {shares} shares of {symbol}. Total: {portfolio[symbol]} shares.")


def remove_holding(portfolio: dict, symbol: str) -> None:
    """Remove a stock from the portfolio."""
    symbol = symbol.upper()
    if symbol in portfolio:
        del portfolio[symbol]
        print(f"Removed {symbol} from portfolio.")
    else:
        print(f"{symbol} not found in portfolio.")


def main():
    portfolio = dict(PORTFOLIO)  # work on a copy

    while True:
        print("\nOptions: [1] View Portfolio  [2] Add Holding  [3] Remove Holding  [4] Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            holdings = calculate_portfolio(portfolio, STOCK_PRICES)
            display_portfolio(holdings)

        elif choice == "2":
            symbol = input("Stock symbol: ").strip().upper()
            if symbol not in STOCK_PRICES:
                print(f"No price defined for {symbol}. Add it to STOCK_PRICES first.")
            else:
                try:
                    shares = int(input("Number of shares: ").strip())
                    add_holding(portfolio, symbol, shares)
                except ValueError:
                    print("Invalid number of shares.")

        elif choice == "3":
            symbol = input("Stock symbol to remove: ").strip().upper()
            remove_holding(portfolio, symbol)

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")


def demo():
    """Run a non-interactive demo of the tracker."""
    portfolio = dict(PORTFOLIO)

    print("\n--- Initial Portfolio ---")
    holdings = calculate_portfolio(portfolio, STOCK_PRICES)
    display_portfolio(holdings)

    print("--- Adding 20 shares of AMZN ---")
    add_holding(portfolio, "AMZN", 20)

    print("\n--- Updated Portfolio ---")
    holdings = calculate_portfolio(portfolio, STOCK_PRICES)
    display_portfolio(holdings)

    print("--- Removing TSLA ---")
    remove_holding(portfolio, "TSLA")

    print("\n--- Final Portfolio ---")
    holdings = calculate_portfolio(portfolio, STOCK_PRICES)
    display_portfolio(holdings)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        main()
