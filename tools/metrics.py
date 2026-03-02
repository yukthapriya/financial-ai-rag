from typing import Dict
import logging

logger = logging.getLogger(__name__)

class MetricsCalculator:
    """Calculate financial metrics"""
    
    @staticmethod
    def calculate_pe_ratio(price: float, earnings_per_share: float) -> float:
        """Calculate Price-to-Earnings ratio"""
        if earnings_per_share == 0:
            return 0
        return price / earnings_per_share
    
    @staticmethod
    def calculate_debt_ratio(total_debt: float, total_assets: float) -> float:
        """Calculate Debt Ratio"""
        if total_assets == 0:
            return 0
        return total_debt / total_assets
    
    @staticmethod
    def calculate_roe(net_income: float, shareholders_equity: float) -> float:
        """Calculate Return on Equity"""
        if shareholders_equity == 0:
            return 0
        return (net_income / shareholders_equity) * 100
    
    @staticmethod
    def calculate_roa(net_income: float, total_assets: float) -> float:
        """Calculate Return on Assets"""
        if total_assets == 0:
            return 0
        return (net_income / total_assets) * 100
    
    @staticmethod
    def calculate_dividend_payout_ratio(dividend_per_share: float, earnings_per_share: float) -> float:
        """Calculate Dividend Payout Ratio"""
        if earnings_per_share == 0:
            return 0
        return (dividend_per_share / earnings_per_share) * 100
    
    @staticmethod
    def calculate_free_cash_flow(operating_cash_flow: float, capital_expenditure: float) -> float:
        """Calculate Free Cash Flow"""
        return operating_cash_flow - capital_expenditure
    
    @staticmethod
    def interpret_metrics(metrics: Dict) -> Dict[str, str]:
        """Interpret financial metrics"""
        interpretation = {}
        
        if 'pe_ratio' in metrics:
            pe = metrics['pe_ratio']
            if pe < 15:
                interpretation['pe_ratio'] = "Undervalued"
            elif pe > 25:
                interpretation['pe_ratio'] = "Overvalued"
            else:
                interpretation['pe_ratio'] = "Fair valued"
        
        if 'debt_ratio' in metrics:
            debt = metrics['debt_ratio']
            if debt < 0.3:
                interpretation['debt_ratio'] = "Low debt"
            elif debt > 0.6:
                interpretation['debt_ratio'] = "High debt"
            else:
                interpretation['debt_ratio'] = "Moderate debt"
        
        if 'roe' in metrics:
            roe = metrics['roe']
            if roe > 15:
                interpretation['roe'] = "Excellent"
            elif roe > 5:
                interpretation['roe'] = "Good"
            else:
                interpretation['roe'] = "Poor"
        
        return interpretation