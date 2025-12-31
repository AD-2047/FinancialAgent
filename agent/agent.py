from utils.config import get_gemini_llm
from agent.tools import (
    get_stock_price,
    get_stock_fundamentals,
    get_stock_news,
    compare_stocks
)
import re

class FinancialAgent:
    """
    Simple Financial Agent that uses tools based on keyword detection
    """
    
    def __init__(self):
        """Initialize the agent"""
        self.llm = get_gemini_llm(temperature=0.7)
        self.conversation_history = []
    
    def _extract_ticker(self, text: str) -> str:
        """
        Extract stock ticker from text
        
        Args:
            text: User input text
            
        Returns:
            Ticker symbol or None
        """
        # Common stock names to ticker mapping
        stock_mapping = {
            'apple': 'AAPL',
            'tesla': 'TSLA',
            'microsoft': 'MSFT',
            'google': 'GOOGL',
            'alphabet': 'GOOGL',
            'amazon': 'AMZN',
            'nvidia': 'NVDA',
            'meta': 'META',
            'facebook': 'META',
            'netflix': 'NFLX',
            'amd': 'AMD',
            'intel': 'INTC',
            'ibm': 'IBM',
            'oracle': 'ORCL',
            'salesforce': 'CRM',
            'adobe': 'ADBE',
            'paypal': 'PYPL',
            'uber': 'UBER',
            'lyft': 'LYFT',
            'airbnb': 'ABNB',
            'spotify': 'SPOT',
            'zoom': 'ZM',
            'shopify': 'SHOP',
            'square': 'SQ',
            'twitter': 'TWTR',
            'snapchat': 'SNAP',
            'pinterest': 'PINS',
            'robinhood': 'HOOD',
            'coinbase': 'COIN',
            'ford': 'F',
            'gm': 'GM',
            'general motors': 'GM',
            'toyota': 'TM',
            'walmart': 'WMT',
            'target': 'TGT',
            'costco': 'COST',
            'starbucks': 'SBUX',
            'mcdonalds': 'MCD',
            'coca cola': 'KO',
            'pepsi': 'PEP',
            'johnson': 'JNJ',
            'pfizer': 'PFE',
            'moderna': 'MRNA',
            'visa': 'V',
            'mastercard': 'MA',
            'jpmorgan': 'JPM',
            'bank of america': 'BAC',
            'wells fargo': 'WFC',
            'goldman sachs': 'GS',
            'morgan stanley': 'MS',
            'boeing': 'BA',
            'lockheed': 'LMT',
            'exxon': 'XOM',
            'chevron': 'CVX',
            'disney': 'DIS',
            'comcast': 'CMCSA',
            'verizon': 'VZ',
            'att': 'T',
        }
        
        text_lower = text.lower()
        
        # Check for company names
        for name, ticker in stock_mapping.items():
            if name in text_lower:
                return ticker
        
        # Look for ticker symbols (2-5 uppercase letters)
        ticker_pattern = r'\b[A-Z]{2,5}\b'
        tickers = re.findall(ticker_pattern, text)
        if tickers:
            return tickers[0]
        
        return None
    
    def _needs_stock_data(self, text: str) -> bool:
        """Check if query needs stock data"""
        keywords = [
            'price', 'stock', 'trading', 'ticker', 'market cap',
            'shares', 'quote', 'current', 'today'
        ]
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in keywords)
    
    def _needs_fundamentals(self, text: str) -> bool:
        """Check if query needs fundamental analysis"""
        keywords = [
            'p/e', 'pe ratio', 'eps', 'earnings', 'fundamental',
            'valuation', 'profit', 'margin', 'dividend', 'peg'
        ]
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in keywords)
    
    def _needs_news(self, text: str) -> bool:
        """Check if query needs news"""
        keywords = ['news', 'latest', 'recent', 'update', 'headline']
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in keywords)
    
    def _needs_comparison(self, text: str) -> bool:
        """Check if query needs stock comparison"""
        keywords = ['compare', 'vs', 'versus', 'difference', 'better']
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in keywords)
    
    def _extract_multiple_tickers(self, text: str) -> list:
        """Extract multiple tickers for comparison"""
        tickers = []
        
        # Stock name mapping
        stock_mapping = {
            'apple': 'AAPL',
            'tesla': 'TSLA',
            'microsoft': 'MSFT',
            'google': 'GOOGL',
            'amazon': 'AMZN',
            'nvidia': 'NVDA',
            'meta': 'META',
            'ford': 'F',
            'gm': 'GM',
        }
        
        text_lower = text.lower()
        
        # Check for company names
        for name, ticker in stock_mapping.items():
            if name in text_lower:
                tickers.append(ticker)
        
        # Look for ticker symbols
        ticker_pattern = r'\b[A-Z]{2,5}\b'
        found_tickers = re.findall(ticker_pattern, text)
        tickers.extend(found_tickers)
        
        # Remove duplicates
        return list(set(tickers))
    
    def chat(self, user_input: str) -> str:
        """
        Process user input and return response
        
        Args:
            user_input: User's question or message
        
        Returns:
            Agent's response as string
        """
        try:
            # Add to conversation history
            self.conversation_history.append(f"User: {user_input}")
            
            # Determine what data we need
            tool_outputs = []
            
            # Check if we need comparison
            if self._needs_comparison(user_input):
                tickers = self._extract_multiple_tickers(user_input)
                if len(tickers) >= 2:
                    ticker_str = ','.join(tickers[:5])  # Max 5 stocks
                    print(f"🔧 Using compare_stocks tool with: {ticker_str}")
                    result = compare_stocks.invoke(ticker_str)
                    tool_outputs.append(f"Comparison Data:\n{result}")
            
            # Check if we need stock price
            elif self._needs_stock_data(user_input):
                ticker = self._extract_ticker(user_input)
                if ticker:
                    print(f"🔧 Using get_stock_price tool for: {ticker}")
                    result = get_stock_price.invoke(ticker)
                    tool_outputs.append(f"Stock Price Data:\n{result}")
            
            # Check if we need fundamentals
            if self._needs_fundamentals(user_input):
                ticker = self._extract_ticker(user_input)
                if ticker:
                    print(f"🔧 Using get_stock_fundamentals tool for: {ticker}")
                    result = get_stock_fundamentals.invoke(ticker)
                    tool_outputs.append(f"Fundamental Analysis:\n{result}")
            
            # Check if we need news
            if self._needs_news(user_input):
                ticker = self._extract_ticker(user_input)
                if ticker:
                    print(f"🔧 Using get_stock_news tool for: {ticker}")
                    result = get_stock_news.invoke(ticker)
                    tool_outputs.append(f"Recent News:\n{result}")
            
            # Build context for LLM
            context = """You are a helpful financial assistant. Answer the user's question using the data provided below.

Guidelines:
- Provide clear, accurate financial information
- Explain any financial terms used
- Be conversational and helpful
- If you have tool data, use it to give specific answers
- If no tool data is provided, use your knowledge to answer

"""
            
            # Add tool outputs if any
            if tool_outputs:
                context += "\n--- DATA FROM TOOLS ---\n"
                context += "\n\n".join(tool_outputs)
                context += "\n--- END OF TOOL DATA ---\n\n"
            
            # Add conversation history (last 3 exchanges)
            if len(self.conversation_history) > 1:
                context += "\nRecent conversation:\n"
                context += "\n".join(self.conversation_history[-6:])
                context += "\n\n"
            
            # Add current question
            context += f"User's current question: {user_input}\n\n"
            context += "Your response:"
            
            # Get response from Gemini
            response = self.llm.invoke(context)
            assistant_message = response.content
            
            # Add to history
            self.conversation_history.append(f"Assistant: {assistant_message}")
            
            # Keep history manageable
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return assistant_message
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            print(f"❌ Agent error: {error_msg}")
            return f"I encountered an error while processing your request. Please try rephrasing your question."
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_history_length(self):
        """Get number of messages in history"""
        return len(self.conversation_history)