from typing import Dict, Any, List
from agents.tools import AgentTools
from rag.pipeline import RAGPipeline
import logging
import json

logger = logging.getLogger(__name__)

class FinancialAgent:
    """Main financial analysis agent"""
    
    def __init__(self, rag_pipeline: RAGPipeline = None):
        """Initialize the agent"""
        self.tools = AgentTools()
        self.rag = rag_pipeline or RAGPipeline()
        self.conversation_history = []
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """Process a user query"""
        logger.info(f"Processing query: {query}")
        
        # Store in history
        self.conversation_history.append({"role": "user", "content": query})
        
        # Identify intent
        intent = self._identify_intent(query)
        logger.info(f"Identified intent: {intent}")
        
        # Execute appropriate action
        response = self._execute_intent(intent, query)
        
        # Store response
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return {
            "query": query,
            "intent": intent,
            "response": response
        }
    
    def _identify_intent(self, query: str) -> str:
        """Identify user intent from query"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["analyze", "analysis"]):
            return "analyze"
        elif any(word in query_lower for word in ["compare", "vs", "versus"]):
            return "compare"
        elif any(word in query_lower for word in ["sector", "industry"]):
            return "sector_analysis"
        elif any(word in query_lower for word in ["info", "information", "about"]):
            return "get_info"
        else:
            return "general_query"
    
    def _execute_intent(self, intent: str, query: str) -> Dict[str, Any]:
        """Execute the identified intent"""
        try:
            if intent == "analyze":
                return self._handle_analysis(query)
            elif intent == "compare":
                return self._handle_comparison(query)
            elif intent == "sector_analysis":
                return self._handle_sector_analysis(query)
            elif intent == "get_info":
                return self._handle_info_request(query)
            else:
                return self._handle_general_query(query)
        except Exception as e:
            logger.error(f"Error executing intent: {str(e)}")
            return {"error": str(e)}
    
    def _handle_analysis(self, query: str) -> Dict[str, Any]:
        """Handle stock analysis request"""
        # Extract symbol from query
        words = query.split()
        symbols = [w.upper() for w in words if len(w) <= 5 and w.isalpha()]
        
        if not symbols:
            return {"response": "Please specify a stock symbol"}
        
        symbol = symbols[0]
        analysis = self.tools.analyze_stock(symbol)
        
        # Add to RAG
        self.rag.add_financial_context(
            symbol=symbol,
            documents=[json.dumps(analysis)],
            metadata_dict={"type": "analysis"}
        )
        
        return analysis
    
    def _handle_comparison(self, query: str) -> Dict[str, Any]:
        """Handle stock comparison request"""
        words = query.split()
        symbols = [w.upper() for w in words if len(w) <= 5 and w.isalpha()]
        
        if len(symbols) < 2:
            return {"response": "Please specify at least 2 stock symbols"}
        
        comparison = self.tools.compare_stocks(symbols)
        return comparison
    
    def _handle_sector_analysis(self, query: str) -> Dict[str, Any]:
        """Handle sector analysis request"""
        sectors = ["technology", "finance", "healthcare", "energy", "consumer"]
        found_sector = None
        
        for sector in sectors:
            if sector in query.lower():
                found_sector = sector
                break
        
        if not found_sector:
            return {"response": f"Please specify a sector: {', '.join(sectors)}"}
        
        sector_analysis = self.tools.get_sector_stocks(found_sector)
        return sector_analysis
    
    def _handle_info_request(self, query: str) -> Dict[str, Any]:
        """Handle stock info request"""
        words = query.split()
        symbols = [w.upper() for w in words if len(w) <= 5 and w.isalpha()]
        
        if not symbols:
            return {"response": "Please specify a stock symbol"}
        
        symbol = symbols[0]
        info = self.tools.get_stock_info(symbol)
        return info
    
    def _handle_general_query(self, query: str) -> Dict[str, Any]:
        """Handle general queries using RAG"""
        rag_results = self.rag.query(query, n_results=3)
        
        response = f"Query: {query}\n"
        if rag_results['documents']:
            response += "Relevant Information:\n"
            for doc, score in zip(rag_results['documents'], rag_results['scores']):
                response += f"- {doc} (Relevance: {score:.2f})\n"
        else:
            response += "No relevant information found in knowledge base."
        
        return {"response": response}
    
    def get_conversation_history(self) -> List[Dict]:
        """Get conversation history"""
        return self.conversation_history
    
    def reset_history(self):
        """Reset conversation history"""
        self.conversation_history = []