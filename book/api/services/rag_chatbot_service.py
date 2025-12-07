from typing import List, Dict, Any
from ..vector_db.vector_db import qdrant_client
from openai import OpenAI
import os
import json
from .logging_service import LoggingService

class RAGChatbotService:
    def __init__(self):
        # Initialize OpenAI client for embeddings and completion
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        # Use the global Qdrant client instance
        self.vector_db = qdrant_client
        # Initialize logging service
        self.logger = LoggingService()

    def get_embedding(self, text: str) -> List[float]:
        """Generate embedding for the given text using OpenAI"""
        response = self.openai_client.embeddings.create(
            input=text,
            model="text-embedding-ada-002"
        )
        return response.data[0].embedding

    def query_knowledge_base(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Query the knowledge base using the vector database"""
        query_embedding = self.get_embedding(query)
        return self.vector_db.search_similar_content(query_embedding, limit)

    def generate_answer(self, query: str, context_chunks: List[Dict[str, Any]]) -> str:
        """Generate an answer based on the query and retrieved context"""
        # Construct context from retrieved chunks
        context_text = "\n".join([chunk["content"] for chunk in context_chunks])
        
        # Create a prompt for the LLM
        prompt = f"""
        You are an AI assistant for the Physical AI & Humanoid Robotics textbook. 
        Answer the user's question based on the provided context from the textbook.
        If you don't know the answer or the context doesn't provide enough information, 
        clearly state that you don't have that information in the textbook.
        
        Context from textbook:
        {context_text}
        
        User question: {query}
        
        Answer:
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an AI assistant for a robotics textbook. Answer questions based on the textbook content provided. Be accurate, helpful, and clearly cite information from the textbook. If the information is not in the provided context, say so."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating answer: {e}")
            return "I encountered an error while generating an answer. Please try again."

    def get_answer(self, query: str, user_id: str = None, chapter_id: str = None) -> Dict[str, Any]:
        """Main method to get an answer to a query using RAG"""
        try:
            # Query the knowledge base
            context_chunks = self.query_knowledge_base(query)

            # Generate an answer based on the context
            answer = self.generate_answer(query, context_chunks)

            # Extract sources from the context chunks
            sources = [chunk["metadata"] for chunk in context_chunks]

            # Calculate a simple confidence score based on the relevance scores
            if context_chunks:
                avg_score = sum(chunk["score"] for chunk in context_chunks) / len(context_chunks)
                confidence = min(avg_score, 1.0)  # Normalize to 0-1 range
            else:
                confidence = 0.0

            # Log the query and response
            self.logger.log_query(
                user_id=user_id,
                query=query,
                response=answer[:100] + "..." if len(answer) > 100 else answer,  # Truncate for logging
                confidence=confidence,
                sources=sources
            )

            # Return the result
            result = {
                "answer": answer,
                "sources": sources,
                "confidence": confidence
            }

            return result
        except Exception as e:
            self.logger.log_error(e, f"Error getting answer for query: {query[:50]}")
            raise e