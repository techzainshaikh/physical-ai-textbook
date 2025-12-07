from qdrant_client import QdrantClient
from qdrant_client.http import models
from dotenv import load_dotenv
import os

load_dotenv()

class QdrantClientWrapper:
    def __init__(self):
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )
        self.collection_name = "textbook_content"
        
        # Create collection if it doesn't exist
        self._create_collection()
    
    def _create_collection(self):
        # Check if collection exists, create if it doesn't
        try:
            self.client.get_collection(self.collection_name)
        except:
            # Create the collection
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE)  # Assuming OpenAI embeddings
            )

    def add_content_chunk(self, chunk_id, content, embedding, metadata=None):
        if metadata is None:
            metadata = {}
        
        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                models.PointStruct(
                    id=chunk_id,
                    vector=embedding,
                    payload={
                        "content": content,
                        "metadata": metadata
                    }
                )
            ]
        )
        
    def search_similar_content(self, query_embedding, limit=5):
        search_result = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=limit
        )
        
        return [
            {
                "content": point.payload["content"],
                "metadata": point.payload["metadata"],
                "score": point.score
            }
            for point in search_result
        ]
        
# Create a global instance
qdrant_client = QdrantClientWrapper()