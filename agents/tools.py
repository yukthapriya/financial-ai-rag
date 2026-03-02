import json
from typing import List, Dict, Any
from data.fetcher import fetcher
from data.processor import DataProcessor
from tools.analysis import FinancialAnalyzer
from tools.metrics import MetricsCalculator
import logging

logger = logging.getLogger(__name__)

class AgentTools:
    """Tools available to the financial agent"""
    
    @staticmethod
    def fetch_stock_data(symbol: str, period: str = "1y") -> Dict[str, Any]:
        """Fetch and process stock data"""
        try:
            df = fetcher.fetch_stock_data(symbol, period)
            if df.empty:
                return {"error": f"No data found for {symbol}"}
            
            # Process data
            df = DataProcessor.calculate_technical_indicators(df)
            df = DataProcessor.calculate_returns(df)
            
            # Get summary
            summary = DataProcessor.generate_summary(df, symbol)
            return summary
        except Exception as e:
            logger.error(f"Error fetching stock data: {str(e)}")
            return {"error": str(e)}
    
    @staticmethod
    def get_stock_info(symbol: str) -> Dict[str, Any]:
        """Get company information"""
        try:
            info = fetcher.fetch_stock_info(symbol)
            return info
        except Exception as e:
            logger.error(f"Error getting stock info: {str(e)}")
            return {"error": str(e)}
    
    @staticmethod
    def analyze_stock(symbol: str) -> Dict[str, Any]:
        """Analyze stock comprehensively"""
        try:
            df = fetcher.fetch_stock_data(symbol, "1y")
            if df.empty:
                return {"error": f"No data for {symbol}"}
            
            df = DataProcessor.calculate_technical_indicators(df)
            df = DataProcessor.calculate_returns(df)
            
            analysis = FinancialAnalyzer.analyze_stock(df, symbol)
            return analysis
        except Exception as e:
            logger.error(f"Error analyzing stock: {str(e)}")
            return {"error": str(e)}
    
    @staticmethod
    def compare_stocks(symbols: List[str]) -> Dict[str, Any]:
        """Compare multiple stocks"""
        try:
            stocks_data = fetcher.fetch_multiple_stocks(symbols)
            comparison = FinancialAnalyzer.compare_stocks(stocks_data)
            return comparison
        except Exception as e:
            logger.error(f"Error comparing stocks: {str(e)}")
            return {"error": str(e)}
    
    @staticmethod
    def get_sector_stocks(sector: str) -> Dict[str, Any]:
        """Get stocks in a sector"""
        try:
            symbols = fetcher.get_sector_stocks(sector)
            stocks_data = fetcher.fetch_multiple_stocks(symbols, "3m")
            
            performance = {}
            for symbol, df in stocks_data.items():
                if not df.empty:
                    performance[symbol] = {
                        "price": float(df['Close'].iloc[-1]),
                        "change": float((df['Close'].iloc[-1] / df['Close'].iloc[0] - 1) * 100)
                    }
            
            return {
                "sector": sector,
                "stocks": performance,
                "avg_change": sum([s['change'] for s in performance.values()]) / len(performance) if performance else 0
            }
        except Exception as e:
            logger.error(f"Error getting sector stocks: {str(e)}")
            return {"error": str(e)}
    
    @staticmethod
    def get_available_tools() -> List[Dict]:
        """Return list of available tools"""
        return [
            {
                "name": "fetch_stock_data",
                "description": "Fetch historical stock data for analysis",
                "parameters": ["symbol", "period"]
            },
            {
                "name": "get_stock_info",
                "description": "Get company information and metrics",
                "parameters": ["symbol"]
            },
            {
                "name": "analyze_stock",
                "description": "Perform comprehensive stock analysis",
                "parameters": ["symbol"]
            },
            {
                "name": "compare_stocks",
                "description": "Compare performance of multiple stocks",
                "parameters": ["symbols"]
            },
            {
                "name": "get_sector_stocks",
                "description": "Get all stocks in a sector and their performance",
                "parameters": ["sector"]
            },
        ]