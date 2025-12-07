import re
from typing import Dict, Any, List
from .rag_chatbot_service import RAGChatbotService

class QuestionProcessorService:
    def __init__(self):
        self.rag_service = RAGChatbotService()

    def preprocess_question(self, question: str) -> str:
        """
        Clean and preprocess the user's question
        """
        # Remove extra whitespace
        question = re.sub(r'\s+', ' ', question.strip())
        
        # Remove special characters that might interfere with processing
        question = re.sub(r'[^\w\s\-\.,;:?!\']', ' ', question)
        
        return question

    def extract_keywords(self, question: str) -> List[str]:
        """
        Extract keywords from the question that will be useful for search
        """
        # Convert to lowercase and split into words
        words = question.lower().split()
        
        # Remove common stop words (simplified list)
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'
        }
        
        keywords = [word for word in words if word not in stop_words and len(word) > 2]
        
        return keywords

    def classify_question_type(self, question: str) -> str:
        """
        Classify the type of question to inform response strategy
        """
        question_lower = question.lower()
        
        # Simple classification based on keywords
        if any(word in question_lower for word in ['what', 'define', 'meaning', 'explain']):
            return 'definition'
        elif any(word in question_lower for word in ['how', 'process', 'procedure', 'way']):
            return 'procedure'
        elif any(word in question_lower for word in ['why', 'reason', 'because']):
            return 'reason'
        elif any(word in question_lower for word in ['when', 'time', 'date']):
            return 'temporal'
        elif any(word in question_lower for word in ['where', 'location', 'place']):
            return 'spatial'
        elif any(word in question_lower for word in ['who', 'person', 'people']):
            return 'entity'
        elif any(word in question_lower for word in ['list', 'enumerate', 'name']):
            return 'enumeration'
        else:
            return 'general'

    def process_question(self, question: str, user_id: str = None, chapter_id: str = None) -> Dict[str, Any]:
        """
        Process the question and return relevant information for RAG
        """
        processed_question = self.preprocess_question(question)
        keywords = self.extract_keywords(processed_question)
        question_type = self.classify_question_type(processed_question)
        
        # Use the RAG service to get an answer
        rag_result = self.rag_service.get_answer(
            query=processed_question,
            user_id=user_id,
            chapter_id=chapter_id
        )
        
        return {
            "original_question": question,
            "processed_question": processed_question,
            "keywords": keywords,
            "question_type": question_type,
            "rag_result": rag_result
        }