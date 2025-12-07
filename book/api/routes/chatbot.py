from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from ..services.question_processor import QuestionProcessorService

router = APIRouter()

# Request model
class ChatbotQueryRequest(BaseModel):
    query: str
    userId: Optional[str] = None
    chapterId: Optional[str] = None

# Response model
class ChatbotQueryResponse(BaseModel):
    answer: str
    sources: List[str]
    confidence: float

@router.post("/chatbot/query", response_model=ChatbotQueryResponse)
async def query_chatbot(request: ChatbotQueryRequest):
    """
    Submit a question about textbook content and receive an answer based on the textbook material.
    """
    try:
        # Initialize the question processor
        processor = QuestionProcessorService()
        
        # Process the question
        result = processor.process_question(
            question=request.query,
            user_id=request.userId,
            chapter_id=request.chapterId
        )
        
        # Extract the RAG result
        rag_result = result["rag_result"]
        
        # Return the answer
        return ChatbotQueryResponse(
            answer=rag_result["answer"],
            sources=rag_result["sources"],
            confidence=rag_result["confidence"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")