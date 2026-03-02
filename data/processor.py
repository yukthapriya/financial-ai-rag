import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """Process and clean financial data"""
    
    @staticmethod
    def calculate_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
        """Calculate technical indicators"""
        if df.empty:
            return df
        
        # Moving averages
        df['MA_20'] = df['Close'].rolling(window=20).mean()
        df['MA_50'] = df['Close'].rolling(window=50).mean()
        df['MA_200'] = df['Close'].rolling(window=200).mean()
        
        # RSI (Relative Strength Index)
        df['RSI'] = DataProcessor._calculate_rsi(df['Close'])
        
        # MACD
        df['MACD'], df['Signal'], df['Histogram'] = DataProcessor._calculate_macd(df['Close'])
        
        # Bollinger Bands
        df['BB_High'], df['BB_Mid'], df['BB_Low'] = DataProcessor._calculate_bollinger_bands(df['Close'])
        
        # Volume indicators
        df['Volume_MA'] = df['Volume'].rolling(window=20).mean()
        
        return df
    
    @staticmethod
    def _calculate_rsi(data: pd.Series, period: int = 14) -> pd.Series:
        """Calculate Relative Strength Index"""
        delta = data.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    @staticmethod
    def _calculate_macd(data: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> Tuple:
        """Calculate MACD"""
        ema_fast = data.ewm(span=fast).mean()
        ema_slow = data.ewm(span=slow).mean()
        macd = ema_fast - ema_slow
        signal_line = macd.ewm(span=signal).mean()
        histogram = macd - signal_line
        return macd, signal_line, histogram
    
    @staticmethod
    def _calculate_bollinger_bands(data: pd.Series, period: int = 20, std_dev: int = 2) -> Tuple:
        """Calculate Bollinger Bands"""
        middle = data.rolling(window=period).mean()
        std = data.rolling(window=period).std()
        upper = middle + (std * std_dev)
        lower = middle - (std * std_dev)
        return upper, middle, lower
    
    @staticmethod
    def calculate_returns(df: pd.DataFrame) -> pd.DataFrame:
        """Calculate daily and cumulative returns"""
        df['Daily_Return'] = df['Close'].pct_change()
        df['Cumulative_Return'] = (1 + df['Daily_Return']).cumprod() - 1
        return df
    
    @staticmethod
    def calculate_volatility(df: pd.DataFrame, window: int = 20) -> float:
        """Calculate volatility"""
        returns = df['Close'].pct_change()
        volatility = returns.rolling(window=window).std()
        return volatility.iloc[-1]
    
    @staticmethod
    def normalize_data(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
        """Normalize specified columns"""
        df_copy = df.copy()
        for col in columns:
            if col in df_copy.columns:
                min_val = df_copy[col].min()
                max_val = df_copy[col].max()
                df_copy[f'{col}_normalized'] = (df_copy[col] - min_val) / (max_val - min_val)
        return df_copy
    
    @staticmethod
    def generate_summary(df: pd.DataFrame, symbol: str) -> Dict:
        """Generate summary statistics"""
        if df.empty:
            return {}
        
        return {
            'symbol': symbol,
            'current_price': df['Close'].iloc[-1],
            'previous_close': df['Close'].iloc[-2] if len(df) > 1 else df['Close'].iloc[-1],
            'high_52w': df['Close'].max(),
            'low_52w': df['Close'].min(),
            'avg_volume': df['Volume'].mean(),
            'daily_change': df['Daily_Return'].iloc[-1] if 'Daily_Return' in df.columns else 0,
            'volatility': DataProcessor.calculate_volatility(df),
            'ma_20': df['MA_20'].iloc[-1] if 'MA_20' in df.columns else None,
            'ma_50': df['MA_50'].iloc[-1] if 'MA_50' in df.columns else None,
            'rsi': df['RSI'].iloc[-1] if 'RSI' in df.columns else None,
        }