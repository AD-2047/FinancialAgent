from agent.tools import get_stock_price

# Test with different stocks
print("Testing different stocks:\n")

stocks = ["AAPL", "TSLA", "MSFT", "NVDA", "AMZN"]

for ticker in stocks:
    print(f"\n{'='*50}")
    print(f"Testing: {ticker}")
    print('='*50)
    result = get_stock_price.invoke(ticker)
    print(result)
    print()

# Test error handling
print("\n" + "="*50)
print("Testing error handling with invalid ticker")
print("="*50)
result = get_stock_price.invoke("INVALID_TICKER_123")
print(result)