#!/usr/bin/env python3
"""
Financial AI RAG System
Agentic Retrieval-Augmented Generation for stock analysis
"""

import logging
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

from agents.financial_agent import FinancialAgent
from rag.pipeline import RAGPipeline
from data.fetcher import fetcher
from ui.cli import app

def main():
    """Main entry point"""
    logger.info("Starting Financial AI RAG System")
    
    try:
        # Initialize components
        rag = RAGPipeline()
        agent = FinancialAgent(rag)
        
        logger.info("System initialized successfully")
        
        # Add some sample data to RAG
        sample_docs = [
            "Apple Inc is a technology company that manufactures iPhones, Macs, and services.",
            "Microsoft is a software company known for Windows and Azure cloud services.",
            "Tesla is an electric vehicle and energy company."
        ]
        
        for doc in sample_docs:
            rag.add_financial_context(
                "MARKET",
                [doc],
                metadata_dict={"type": "general"}
            )
        
        logger.info("Sample data added to knowledge base")
        
    except Exception as e:
        logger.error(f"Error initializing system: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())