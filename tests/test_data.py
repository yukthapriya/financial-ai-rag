import pytest
from data.fetcher import StockDataFetcher
from data.processor import DataProcessor
import pandas as pd

class TestStockDataFetcher:
    
    @pytest.fixture
    def fetcher_instance(self):
        return StockDataFetcher()
    
    def test_fetch_stock_data(self, fetcher_instance):
        df = fetcher_instance.fetch_stock_data("AAPL", period="1mo")
        assert not df.empty
        assert "Close" in df.columns
    
    def test_fetch_stock_info(self, fetcher_instance):
        info = fetcher_instance.fetch_stock_info("AAPL")
        assert info.get("symbol") == "AAPL"
        assert "name" in info

class TestDataProcessor:
    
    @pytest.fixture
    def sample_data(self):
        dates = pd.date_range("2024-01-01", periods=100)
        data = {
            "Close": [100 + i*0.5 for i in range(100)],
            "Volume": [1000000]*100
        }
        return pd.DataFrame(data, index=dates)
    
    def test_calculate_technical_indicators(self, sample_data):
        result = DataProcessor.calculate_technical_indicators(sample_data)
        assert "MA_20" in result.columns
        assert "RSI" in result.columns
        assert "MACD" in result.columns
    
    def test_calculate_returns(self, sample_data):
        result = DataProcessor.calculate_returns(sample_data)
        assert "Daily_Return" in result.columns
        assert "Cumulative_Return" in result.columns