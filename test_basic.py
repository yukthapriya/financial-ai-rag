#!/usr/bin/env python3
"""Test basic system functionality"""

import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

print("=" * 60)
print("FINANCIAL AI RAG - SYSTEM TEST")
print("=" * 60)

# Test 1: Config loading
print("\n[1] Testing Config Loading...")
try:
    from config.settings import settings
    print("✓ Config loaded")
    print(f"  - Data path: {settings.DATA_PATH}")
    print(f"  - Vector DB: {settings.VECTOR_DB_PATH}")
except Exception as e:
    print(f"✗ Config error: {e}")
    sys.exit(1)

# Test 2: Data Fetcher
print("\n[2] Testing Stock Data Fetcher...")
try:
    from data.fetcher import fetcher
    print("✓ Data fetcher initialized")
    
    # Try fetching a small dataset
    print("  Fetching AAPL data (1 month)...")
    df = fetcher.fetch_stock_data("AAPL", period="1mo")
    
    if not df.empty:
        print(f"✓ Successfully fetched {len(df)} rows of data")
        print(f"  Latest price: ${df['Close'].iloc[-1]:.2f}")
    else:
        print("⚠ No data returned")
except Exception as e:
    print(f"✗ Data fetcher error: {e}")

# Test 3: Data Processor
print("\n[3] Testing Data Processor...")
try:
    from data.processor import DataProcessor
    from data.fetcher import fetcher
    
    df = fetcher.fetch_stock_data("AAPL", period="1mo")
    if not df.empty:
        df = DataProcessor.calculate_technical_indicators(df)
        df = DataProcessor.calculate_returns(df)
        print("✓ Data processor working")
        print(f"  - Calculated MA_20, RSI, MACD, etc.")
except Exception as e:
    print(f"✗ Data processor error: {e}")

# Test 4: Embeddings
print("\n[4] Testing Embeddings...")
try:
    from embeddings.embedder import embedder
    
    test_text = "Apple Inc stock analysis"
    embedding = embedder.encode(test_text)
    print("✓ Embeddings working")
    print(f"  - Embedding dimension: {len(embedding)}")
except Exception as e:
    print(f"✗ Embeddings error: {e}")

# Test 5: RAG Pipeline
print("\n[5] Testing RAG Pipeline...")
try:
    from rag.pipeline import RAGPipeline
    
    rag = RAGPipeline()
    
    # Add sample documents
    docs = [
        "Apple Inc manufactures iPhones and Macs",
        "Microsoft provides cloud services with Azure",
        "Tesla manufactures electric vehicles"
    ]
    
    rag.add_financial_context("TEST", docs)
    print(f"✓ RAG pipeline working")
    print(f"  - Added {len(docs)} documents")
    
    # Test retrieval
    results = rag.query("iPhone manufacturer", n_results=2)
    print(f"  - Retrieved {len(results['documents'])} documents")
except Exception as e:
    print(f"✗ RAG error: {e}")

# Test 6: Financial Tools
print("\n[6] Testing Financial Analysis Tools...")
try:
    from tools.analysis import FinancialAnalyzer
    from data.fetcher import fetcher
    from data.processor import DataProcessor
    
    df = fetcher.fetch_stock_data("AAPL", period="1mo")
    if not df.empty:
        df = DataProcessor.calculate_technical_indicators(df)
        df = DataProcessor.calculate_returns(df)
        analysis = FinancialAnalyzer.analyze_stock(df, "AAPL")
        print("✓ Financial analysis tools working")
        print(f"  - Current price: ${analysis.get('current_price', 'N/A')}")
except Exception as e:
    print(f"✗ Financial tools error: {e}")

# Test 7: Agent
print("\n[7] Testing Financial Agent...")
try:
    from agents.financial_agent import FinancialAgent
    
    agent = FinancialAgent()
    print("✓ Financial agent initialized")
    print("  - Ready for queries")
except Exception as e:
    print(f"✗ Agent error: {e}")

print("\n" + "=" * 60)
print("✓ SYSTEM TEST COMPLETE")
print("=" * 60)
print("\nNext steps:")
print("1. Run: python -m ui.cli interactive")
print("2. Or run: python -m ui.cli analyze AAPL")
print("=" * 60)