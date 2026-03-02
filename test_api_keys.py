#!/usr/bin/env python3
"""Test if API keys are working"""

import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

ALPHA_VANTAGE_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
FINNHUB_KEY = os.getenv("FINNHUB_API_KEY")

def test_alpha_vantage():
    """Test Alpha Vantage API"""
    print("Testing Alpha Vantage API...")
    
    if not ALPHA_VANTAGE_KEY:
        print("❌ ALPHA_VANTAGE_API_KEY not set")
        return False
    
    url = f"https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": "AAPL",
        "apikey": ALPHA_VANTAGE_KEY
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if "Global Quote" in data and data["Global Quote"]:
            print(f"✓ Alpha Vantage Working!")
            print(f"  Current AAPL Price: ${data['Global Quote'].get('05. price', 'N/A')}")
            return True
        else:
            print(f"❌ Alpha Vantage Error: {data.get('Note', 'Unknown error')}")
            return False
    except Exception as e:
        print(f"❌ Alpha Vantage Error: {str(e)}")
        return False

def test_finnhub():
    """Test Finnhub API"""
    print("\nTesting Finnhub API...")
    
    if not FINNHUB_KEY:
        print("⚠ FINNHUB_API_KEY not set (optional)")
        return False
    
    url = "https://finnhub.io/api/v1/quote"
    params = {
        "symbol": "AAPL",
        "token": FINNHUB_KEY
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if "c" in data:  # c = current price
            print(f"✓ Finnhub Working!")
            print(f"  Current AAPL Price: ${data['c']}")
            return True
        else:
            print(f"❌ Finnhub Error: {data}")
            return False
    except Exception as e:
        print(f"❌ Finnhub Error: {str(e)}")
        return False

def main():
    print("=" * 50)
    print("API Key Verification Test")
    print("=" * 50)
    
    alpha_ok = test_alpha_vantage()
    finnhub_ok = test_finnhub()
    
    print("\n" + "=" * 50)
    print("Summary:")
    print(f"Alpha Vantage: {'✓ OK' if alpha_ok else '❌ Failed'}")
    print(f"Finnhub: {'✓ OK' if finnhub_ok else '⚠ Not configured'}")
    print("=" * 50)

if __name__ == "__main__":
    main()