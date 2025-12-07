import re
from typing import List, Dict, Any
from ..vector_db.vector_db import qdrant_client
from ..services.rag_chatbot_service import RAGChatbotService

class TextChunker:
    def __init__(self, max_chunk_size: int = 1000, overlap: int = 200):
        self.max_chunk_size = max_chunk_size
        self.overlap = overlap
        self.rag_service = RAGChatbotService()

    def chunk_text(self, text: str, source_metadata: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Split text into overlapping chunks that fit within the max_chunk_size
        """
        if source_metadata is None:
            source_metadata = {}

        # Split text into sentences
        sentences = re.split(r'[.!?]+', text)
        
        # Filter out empty sentences and clean whitespace
        sentences = [s.strip() for s in sentences if s.strip()]
        
        chunks = []
        current_chunk = ""
        current_size = 0
        
        for sentence in sentences:
            # Add a period back to each sentence except the last one
            sentence = sentence + "."
            
            # If adding this sentence would exceed max_chunk_size
            if current_size + len(sentence) > self.max_chunk_size:
                # Save the current chunk if it's not empty
                if current_chunk.strip():
                    chunks.append({
                        "text": current_chunk.strip(),
                        "metadata": source_metadata
                    })
                
                # Start a new chunk, possibly with overlap from the previous chunk
                if self.overlap > 0 and current_chunk:
                    # Get the last part of the previous chunk to create overlap
                    overlap_start = max(0, len(current_chunk) - self.overlap)
                    current_chunk = current_chunk[overlap_start:] + " " + sentence
                else:
                    current_chunk = sentence
                
                current_size = len(current_chunk)
            else:
                # Add the sentence to the current chunk
                current_chunk += " " + sentence
                current_size = len(current_chunk)

        # Add the last chunk if it exists
        if current_chunk.strip():
            chunks.append({
                "text": current_chunk.strip(),
                "metadata": source_metadata
            })
        
        return chunks

    def chunk_and_index_text(self, text: str, text_id: str, source_metadata: Dict[str, Any] = None) -> List[str]:
        """
        Chunk text and store the chunks in the vector database
        """
        if source_metadata is None:
            source_metadata = {"source_id": text_id}
        else:
            source_metadata["source_id"] = text_id

        chunks = self.chunk_text(text, source_metadata)
        chunk_ids = []

        for i, chunk in enumerate(chunks):
            chunk_id = f"{text_id}_chunk_{i}"
            chunk_ids.append(chunk_id)
            
            # Create embedding for the chunk
            embedding = self.rag_service.get_embedding(chunk["text"])
            
            # Store in vector database
            qdrant_client.add_content_chunk(
                chunk_id=chunk_id,
                content=chunk["text"],
                embedding=embedding,
                metadata=chunk["metadata"]
            )
        
        return chunk_ids