from sentence_transformers import SentenceTransformer
from typing import List, Union
import numpy as np
import logging

logger = logging.getLogger(__name__)

class EmbeddingGenerator:
    """Generate embeddings for financial texts"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize with sentence transformer model"""
        logger.info(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name
    
    def encode(self, texts: Union[str, List[str]]) -> Union[np.ndarray, List[np.ndarray]]:
        """Encode text(s) to embeddings"""
        if isinstance(texts, str):
            return self.model.encode(texts)
        return self.model.encode(texts)
    
    def encode_documents(self, documents: List[str]) -> List[np.ndarray]:
        """Encode multiple documents"""
        return self.model.encode(documents)
    
    def encode_query(self, query: str) -> np.ndarray:
        """Encode a query"""
        return self.model.encode(query)
    
    def similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts"""
        embeddings = self.model.encode([text1, text2])
        from sklearn.metrics.pairwise import cosine_similarity
        return cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    
    def batch_similarity(self, query: str, texts: List[str]) -> List[float]:
        """Calculate similarity between query and multiple texts"""
        query_embedding = self.model.encode(query)
        text_embeddings = self.model.encode(texts)
        from sklearn.metrics.pairwise import cosine_similarity
        similarities = cosine_similarity([query_embedding], text_embeddings)[0]
        return similarities.tolist()

# Initialize default embedder
embedder = EmbeddingGenerator()