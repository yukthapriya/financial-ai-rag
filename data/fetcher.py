import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from pathlib import Path
import json
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

class StockDataFetcher:
    """Fetches historical and real-time stock data"""
    
    def __init__(self):
        self.data_path = Path(settings.DATA_PATH)
        self.data_path.mkdir(parents=True, exist_ok=True)
        self.cache_file = self.data_path / "stocks_metadata.json"
    
    def fetch_stock_data(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d"
    ) -> pd.DataFrame:
        """Fetch historical stock data"""
        try:
            logger.info(f"Fetching data for {symbol} ({period})")
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period, interval=interval)
            return hist
        except Exception as e:
            logger.error(f"Error fetching {symbol}: {str(e)}")
            return pd.DataFrame()
    
    def fetch_stock_info(self, symbol: str) -> Dict:
        """Fetch company information"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return {
                'symbol': symbol,
                'name': info.get('longName', ''),
                'sector': info.get('sector', ''),
                'industry': info.get('industry', ''),
                'marketCap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'dividend_yield': info.get('dividendYield', 0),
                '52_week_high': info.get('fiftyTwoWeekHigh', 0),
                '52_week_low': info.get('fiftyTwoWeekLow', 0),
                'currency': info.get('currency', 'USD'),
                'exchange': info.get('exchange', ''),
            }
        except Exception as e:
            logger.error(f"Error fetching info for {symbol}: {str(e)}")
            return {}
    
    def fetch_multiple_stocks(
        self,
        symbols: List[str],
        period: str = "1y"
    ) -> Dict[str, pd.DataFrame]:
        """Fetch data for multiple stocks"""
        results = {}
        for symbol in symbols:
            results[symbol] = self.fetch_stock_data(symbol, period)
        return results
    
    def save_stock_data(self, symbol: str, df: pd.DataFrame):
        """Save stock data locally"""
        file_path = self.data_path / f"{symbol.lower()}_data.csv"
        df.to_csv(file_path)
        logger.info(f"Saved data for {symbol} to {file_path}")
    
    def load_stock_data(self, symbol: str) -> Optional[pd.DataFrame]:
        """Load stock data from local cache"""
        file_path = self.data_path / f"{symbol.lower()}_data.csv"
        if file_path.exists():
            return pd.read_csv(file_path, index_col=0, parse_dates=True)
        return None
    
    def get_sector_stocks(self, sector: str, limit: int = 10) -> List[str]:
        """Get popular stocks in a sector"""
        sector_symbols = {
            'technology': ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA'],
            'finance': ['JPM', 'BAC', 'GS', 'WFC', 'CITI'],
            'healthcare': ['JNJ', 'UNH', 'PFE', 'ABBV', 'TMO'],
            'energy': ['XOM', 'CVX', 'COP', 'MPC', 'SLB'],
            'consumer': ['WMT', 'COST', 'KO', 'MCD', 'NKE'],
        }
        return sector_symbols.get(sector.lower(), [])[:limit]

# Initialize fetcher
fetcher = StockDataFetcher()