import chromadb
from typing import List, Dict, Tuple
import logging
from config.settings import settings

logger = logging.getLogger(__name__)

class FinancialRetriever:
    """Retrieve relevant financial documents using Chroma"""
    
    def __init__(self, persist_directory: str = None):
        """Initialize Chroma client with new API"""
        self.persist_directory = persist_directory or settings.CHROMA_PERSIST_DIRECTORY
        
        # Use new Chroma API (v0.4+)
        self.client = chromadb.PersistentClient(
            path=self.persist_directory
        )
        
        self.collection = self.client.get_or_create_collection(
            name="financial_documents",
            metadata={"hnsw:space": "cosine"}
        )
        logger.info(f"Initialized Chroma retriever at {self.persist_directory}")
    
    def add_documents(
        self,
        documents: List[str],
        metadatas: List[Dict] = None,
        ids: List[str] = None
    ):
        """Add documents to collection"""
        if not documents:
            return
        
        if metadatas is None:
            metadatas = [{"source": "unknown"} for _ in documents]
        
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        try:
            self.collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids
            )
            logger.info(f"Added {len(documents)} documents to collection")
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
    
    def retrieve(
        self,
        query: str,
        n_results: int = 5
    ) -> Tuple[List[str], List[Dict], List[float]]:
        """Retrieve top k relevant documents"""
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            documents = results['documents'][0] if results['documents'] else []
            metadatas = results['metadatas'][0] if results['metadatas'] else []
            distances = results['distances'][0] if results['distances'] else []
            
            # Convert distances to similarity scores
            similarities = [1 - d for d in distances]
            
            return documents, metadatas, similarities
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            return [], [], []
    
    def retrieve_by_metadata(
        self,
        filter_dict: Dict,
        n_results: int = 5
    ) -> Tuple[List[str], List[Dict]]:
        """Retrieve documents by metadata"""
        try:
            results = self.collection.get(
                where=filter_dict,
                limit=n_results
            )
            return results.get('documents', []), results.get('metadatas', [])
        except Exception as e:
            logger.error(f"Error retrieving by metadata: {str(e)}")
            return [], []
    
    def delete_documents(self, ids: List[str]):
        """Delete documents by IDs"""
        try:
            self.collection.delete(ids=ids)
            logger.info(f"Deleted {len(ids)} documents")
        except Exception as e:
            logger.error(f"Error deleting documents: {str(e)}")
    
    def clear_collection(self):
        """Clear all documents from collection"""
        try:
            self.client.delete_collection(name="financial_documents")
            self.collection = self.client.get_or_create_collection(
                name="financial_documents",
                metadata={"hnsw:space": "cosine"}
            )
            logger.info("Cleared collection")
        except Exception as e:
            logger.error(f"Error clearing collection: {str(e)}")
    
    def get_collection_count(self) -> int:
        """Get number of documents in collection"""
        try:
            return self.collection.count()
        except Exception as e:
            logger.error(f"Error getting count: {str(e)}")
            return 0