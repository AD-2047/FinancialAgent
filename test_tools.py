from agent.tools import (
    get_stock_price,
    get_stock_fundamentals,
    get_stock_news,
    compare_stocks
)

print("=" * 60)
print("Testing Stock Data Tools")
print("=" * 60)

# Test 1: Get stock price
print("\n[Test 1] Getting Apple (AAPL) stock price...")
print("-" * 60)
result = get_stock_price.invoke("AAPL")
print(result)

# Test 2: Get fundamentals
print("\n[Test 2] Getting Tesla (TSLA) fundamentals...")
print("-" * 60)
result = get_stock_fundamentals.invoke("TSLA")
print(result)

# Test 3: Get news
print("\n[Test 3] Getting Microsoft (MSFT) news...")
print("-" * 60)
result = get_stock_news.invoke("MSFT")
print(result)

# Test 4: Compare stocks
print("\n[Test 4] Comparing AAPL, MSFT, GOOGL...")
print("-" * 60)
result = compare_stocks.invoke("AAPL,MSFT,GOOGL")
print(result)

print("\n" + "=" * 60)
print("All tool tests completed! ✅")
print("=" * 60)