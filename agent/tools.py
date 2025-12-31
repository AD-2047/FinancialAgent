import yfinance as yf
from langchain.tools import tool
from typing import Optional
import pandas as pd
from datetime import datetime, timedelta

@tool
def get_stock_price(ticker: str) -> str:
    """
    Get the current stock price and basic information for a given ticker symbol.
    
    Args:
        ticker: Stock ticker symbol (e.g., 'AAPL', 'TSLA', 'MSFT')
    
    Returns:
        String with current price and basic stock information
    """
    try:
        stock = yf.Ticker(ticker.upper())
        info = stock.info
        
        # Get current price
        current_price = info.get('currentPrice') or info.get('regularMarketPrice', 'N/A')
        
        # Get other key metrics
        previous_close = info.get('previousClose', 'N/A')
        open_price = info.get('open', 'N/A')
        day_high = info.get('dayHigh', 'N/A')
        day_low = info.get('dayLow', 'N/A')
        volume = info.get('volume', 'N/A')
        market_cap = info.get('marketCap', 'N/A')
        
        # Format market cap
        if isinstance(market_cap, (int, float)):
            if market_cap >= 1e12:
                market_cap_str = f"${market_cap/1e12:.2f}T"
            elif market_cap >= 1e9:
                market_cap_str = f"${market_cap/1e9:.2f}B"
            elif market_cap >= 1e6:
                market_cap_str = f"${market_cap/1e6:.2f}M"
            else:
                market_cap_str = f"${market_cap:,.0f}"
        else:
            market_cap_str = "N/A"
        
        result = f"""
Stock: {ticker.upper()} - {info.get('longName', 'N/A')}

Current Price: ${current_price}
Previous Close: ${previous_close}
Open: ${open_price}
Day Range: ${day_low} - ${day_high}
Volume: {volume:,} shares
Market Cap: {market_cap_str}

Sector: {info.get('sector', 'N/A')}
Industry: {info.get('industry', 'N/A')}
"""
        return result.strip()
        
    except Exception as e:
        return f"Error fetching data for {ticker}: {str(e)}"


@tool
def get_stock_fundamentals(ticker: str) -> str:
    """
    Get fundamental analysis metrics for a stock (P/E ratio, EPS, etc.)
    
    Args:
        ticker: Stock ticker symbol (e.g., 'AAPL', 'TSLA', 'MSFT')
    
    Returns:
        String with fundamental metrics
    """
    try:
        stock = yf.Ticker(ticker.upper())
        info = stock.info
        
        # Get fundamental metrics
        pe_ratio = info.get('trailingPE', 'N/A')
        forward_pe = info.get('forwardPE', 'N/A')
        peg_ratio = info.get('pegRatio', 'N/A')
        price_to_book = info.get('priceToBook', 'N/A')
        eps = info.get('trailingEps', 'N/A')
        dividend_yield = info.get('dividendYield', 'N/A')
        
        # Format dividend yield as percentage
        if isinstance(dividend_yield, (int, float)):
            dividend_yield_str = f"{dividend_yield * 100:.2f}%"
        else:
            dividend_yield_str = "N/A"
        
        # Get profitability metrics
        profit_margin = info.get('profitMargins', 'N/A')
        if isinstance(profit_margin, (int, float)):
            profit_margin_str = f"{profit_margin * 100:.2f}%"
        else:
            profit_margin_str = "N/A"
        
        result = f"""
Fundamental Analysis for {ticker.upper()}:

Valuation Metrics:
- P/E Ratio (Trailing): {pe_ratio}
- P/E Ratio (Forward): {forward_pe}
- PEG Ratio: {peg_ratio}
- Price to Book: {price_to_book}

Profitability:
- EPS (Trailing): ${eps}
- Profit Margin: {profit_margin_str}

Dividends:
- Dividend Yield: {dividend_yield_str}

52 Week Range: ${info.get('fiftyTwoWeekLow', 'N/A')} - ${info.get('fiftyTwoWeekHigh', 'N/A')}
"""
        return result.strip()
        
    except Exception as e:
        return f"Error fetching fundamentals for {ticker}: {str(e)}"


@tool
def get_stock_news(ticker: str) -> str:
    """
    Get recent news headlines for a stock
    
    Args:
        ticker: Stock ticker symbol (e.g., 'AAPL', 'TSLA', 'MSFT')
    
    Returns:
        String with recent news headlines
    """
    try:
        stock = yf.Ticker(ticker.upper())
        news = stock.news
        
        if not news:
            return f"No recent news found for {ticker.upper()}"
        
        result = f"Recent news for {ticker.upper()}:\n\n"
        
        # Get top 5 news items
        for i, item in enumerate(news[:5], 1):
            title = item.get('title', 'N/A')
            publisher = item.get('publisher', 'N/A')
            link = item.get('link', '#')
            
            # Convert timestamp to readable date
            timestamp = item.get('providerPublishTime', None)
            if timestamp:
                date = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M')
            else:
                date = 'N/A'
            
            result += f"{i}. {title}\n"
            result += f"   Source: {publisher} | Date: {date}\n"
            result += f"   Link: {link}\n\n"
        
        return result.strip()
        
    except Exception as e:
        return f"Error fetching news for {ticker}: {str(e)}"


@tool
def compare_stocks(tickers: str) -> str:
    """
    Compare multiple stocks side by side
    
    Args:
        tickers: Comma-separated stock ticker symbols (e.g., 'AAPL,MSFT,GOOGL')
    
    Returns:
        String with comparison data
    """
    try:
        ticker_list = [t.strip().upper() for t in tickers.split(',')]
        
        if len(ticker_list) < 2:
            return "Please provide at least 2 ticker symbols separated by commas"
        
        if len(ticker_list) > 5:
            return "Please limit comparison to maximum 5 stocks"
        
        comparison_data = []
        
        for ticker in ticker_list:
            try:
                stock = yf.Ticker(ticker)
                info = stock.info
                
                comparison_data.append({
                    'Ticker': ticker,
                    'Name': info.get('longName', 'N/A')[:30],
                    'Price': f"${info.get('currentPrice', 'N/A')}",
                    'Market Cap': info.get('marketCap', 0),
                    'P/E Ratio': info.get('trailingPE', 'N/A'),
                    'Sector': info.get('sector', 'N/A')
                })
            except:
                comparison_data.append({
                    'Ticker': ticker,
                    'Name': 'Error',
                    'Price': 'N/A',
                    'Market Cap': 0,
                    'P/E Ratio': 'N/A',
                    'Sector': 'N/A'
                })
        
        # Create comparison table
        result = "Stock Comparison:\n\n"
        
        for stock in comparison_data:
            # Format market cap
            mc = stock['Market Cap']
            if isinstance(mc, (int, float)) and mc > 0:
                if mc >= 1e12:
                    mc_str = f"${mc/1e12:.2f}T"
                elif mc >= 1e9:
                    mc_str = f"${mc/1e9:.2f}B"
                elif mc >= 1e6:
                    mc_str = f"${mc/1e6:.2f}M"
                else:
                    mc_str = f"${mc:,.0f}"
            else:
                mc_str = "N/A"
            
            result += f"{stock['Ticker']} - {stock['Name']}\n"
            result += f"  Price: {stock['Price']} | Market Cap: {mc_str}\n"
            result += f"  P/E: {stock['P/E Ratio']} | Sector: {stock['Sector']}\n\n"
        
        return result.strip()
        
    except Exception as e:
        return f"Error comparing stocks: {str(e)}"


# List of all tools
STOCK_TOOLS = [
    get_stock_price,
    get_stock_fundamentals,
    get_stock_news,
    compare_stocks
]