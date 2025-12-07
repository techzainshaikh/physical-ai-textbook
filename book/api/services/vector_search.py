from typing import List, Dict, Any
from ..vector_db.vector_db import qdrant_client
from ..services.rag_chatbot_service import RAGChatbotService

class VectorSearchService:
    def __init__(self):
        self.rag_service = RAGChatbotService()
        self.vector_db = qdrant_client

    def search_by_text(self, query_text: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for content similar to the query text
        """
        # Get embedding for the query
        query_embedding = self.rag_service.get_embedding(query_text)
        
        # Search in vector database
        results = self.vector_db.search_similar_content(query_embedding, limit)
        
        return results

    def search_by_embedding(self, query_embedding: List[float], limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for content similar to the given embedding
        """
        # Search in vector database
        results = self.vector_db.search_similar_content(query_embedding, limit)
        
        return results

    def search_by_metadata_filter(self, metadata_filter: Dict[str, Any], query_text: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for content similar to the query text, but filtered by metadata
        """
        # This would require a more advanced implementation that Qdrant supports
        # For now, just do a regular search and filter afterwards
        all_results = self.search_by_text(query_text, limit * 2)  # Get more results to account for filtering
        
        filtered_results = []
        for result in all_results:
            matches_filter = True
            for key, value in metadata_filter.items():
                if result['metadata'].get(key) != value:
                    matches_filter = False
                    break
            if matches_filter:
                filtered_results.append(result)
        
        return filtered_results[:limit]