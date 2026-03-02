import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import logging

logger = logging.getLogger(__name__)

class FinancialAnalyzer:
    """Core financial analysis tools"""
    
    @staticmethod
    def analyze_stock(df: pd.DataFrame, symbol: str) -> Dict:
        """Comprehensive stock analysis"""
        if df.empty:
            return {"error": "No data available"}
        
        analysis = {
            "symbol": symbol,
            "current_price": float(df['Close'].iloc[-1]),
            "price_change_percent": float((df['Close'].iloc[-1] / df['Close'].iloc[-2] - 1) * 100) if len(df) > 1 else 0,
            "high_52w": float(df['Close'].max()),
            "low_52w": float(df['Close'].min()),
            "avg_volume": float(df['Volume'].mean()),
        }
        
        # Technical analysis
        if 'RSI' in df.columns:
            analysis['rsi'] = float(df['RSI'].iloc[-1])
            analysis['rsi_signal'] = FinancialAnalyzer._interpret_rsi(df['RSI'].iloc[-1])
        
        if 'MA_20' in df.columns:
            analysis['ma_20'] = float(df['MA_20'].iloc[-1])
            analysis['ma_50'] = float(df['MA_50'].iloc[-1])
            analysis['trend'] = FinancialAnalyzer._identify_trend(df)
        
        return analysis
    
    @staticmethod
    def _interpret_rsi(rsi: float) -> str:
        """Interpret RSI value"""
        if rsi > 70:
            return "Overbought"
        elif rsi < 30:
            return "Oversold"
        else:
            return "Neutral"
    
    @staticmethod
    def _identify_trend(df: pd.DataFrame) -> str:
        """Identify market trend"""
        if 'MA_20' not in df.columns or 'MA_50' not in df.columns:
            return "Insufficient data"
        
        ma_20 = df['MA_20'].iloc[-1]
        ma_50 = df['MA_50'].iloc[-1]
        price = df['Close'].iloc[-1]
        
        if price > ma_20 > ma_50:
            return "Uptrend"
        elif price < ma_20 < ma_50:
            return "Downtrend"
        else:
            return "Sideways"
    
    @staticmethod
    def compare_stocks(stocks_data: Dict[str, pd.DataFrame]) -> Dict:
        """Compare multiple stocks"""
        comparison = {}
        for symbol, df in stocks_data.items():
            if not df.empty:
                comparison[symbol] = {
                    "current_price": float(df['Close'].iloc[-1]),
                    "volatility": float(df['Close'].pct_change().std()),
                    "returns_ytd": float((df['Close'].iloc[-1] / df['Close'].iloc[0] - 1) * 100),
                }
        return comparison
    
    @staticmethod
    def calculate_sector_performance(sector_stocks: Dict[str, pd.DataFrame]) -> Dict:
        """Calculate sector performance"""
        sector_returns = []
        for symbol, df in sector_stocks.items():
            if not df.empty:
                returns = (df['Close'].iloc[-1] / df['Close'].iloc[0] - 1) * 100
                sector_returns.append(returns)
        
        if sector_returns:
            return {
                "average_return": float(np.mean(sector_returns)),
                "best_performer": max(sector_stocks.keys(),
                                    key=lambda s: (sector_stocks[s]['Close'].iloc[-1] / 
                                                  sector_stocks[s]['Close'].iloc[0] - 1)),
                "worst_performer": min(sector_stocks.keys(),
                                     key=lambda s: (sector_stocks[s]['Close'].iloc[-1] / 
                                                   sector_stocks[s]['Close'].iloc[0] - 1)),
            }
        return {}