from typing import List, Dict, Tuple
import logging
from embeddings.embedder import embedder
from rag.retriever import FinancialRetriever

logger = logging.getLogger(__name__)

class RAGPipeline:
    """Complete RAG pipeline for financial analysis"""
    
    def __init__(self, retriever: FinancialRetriever = None):
        """Initialize RAG pipeline"""
        self.retriever = retriever or FinancialRetriever()
        self.embedder = embedder
    
    def add_financial_context(
        self,
        symbol: str,
        documents: List[str],
        metadata_dict: Dict = None
    ):
        """Add financial documents to knowledge base"""
        if metadata_dict is None:
            metadata_dict = {}
        
        metadatas = [
            {
                "symbol": symbol,
                "type": "financial_data",
                **metadata_dict
            }
            for _ in documents
        ]
        
        ids = [f"{symbol}_{i}" for i in range(len(documents))]
        
        self.retriever.add_documents(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        logger.info(f"Added {len(documents)} documents for {symbol}")
    
    def query(
        self,
        query: str,
        n_results: int = 5,
        min_score: float = 0.0
    ) -> Dict:
        """Query the RAG pipeline"""
        # Retrieve relevant documents
        documents, metadatas, scores = self.retriever.retrieve(
            query=query,
            n_results=n_results
        )
        
        # Filter by minimum score
        filtered_results = [
            (doc, meta, score)
            for doc, meta, score in zip(documents, metadatas, scores)
            if score >= min_score
        ]
        
        return {
            "query": query,
            "documents": [r[0] for r in filtered_results],
            "metadatas": [r[1] for r in filtered_results],
            "scores": [r[2] for r in filtered_results],
        }
    
    def query_with_context(
        self,
        query: str,
        n_results: int = 5
    ) -> str:
        """Query and format with context"""
        results = self.query(query, n_results)
        
        context = "Retrieved Context:\n"
        for i, (doc, meta, score) in enumerate(
            zip(results["documents"], results["metadatas"], results["scores"])
        ):
            context += f"\n[{i+1}] (Score: {score:.2f})\n"
            context += f"Symbol: {meta.get('symbol', 'N/A')}\n"
            context += f"Content: {doc}\n"
        
        return context