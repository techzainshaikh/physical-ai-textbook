import logging
import json
from datetime import datetime
from typing import Dict, Any

class LoggingService:
    def __init__(self, logger_name: str = "RAGChatbot"):
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(logging.INFO)
        
        # Create console handler if not exists
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def log_query(self, user_id: str, query: str, response: str, confidence: float, sources: list):
        """
        Log a chatbot query and response
        """
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id if user_id else "anonymous",
            "query": query,
            "response": response,
            "confidence": confidence,
            "sources": sources
        }
        
        self.logger.info(f"Query processed: {json.dumps(log_data)}")

    def log_error(self, error: Exception, context: str = ""):
        """
        Log an error with context
        """
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "context": context,
            "error": str(error),
            "error_type": type(error).__name__
        }
        
        self.logger.error(f"Error occurred: {json.dumps(log_data)}")

    def log_system_event(self, event_type: str, details: Dict[str, Any]):
        """
        Log a system event
        """
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": event_type,
            "details": details
        }
        
        self.logger.info(f"System event: {json.dumps(log_data)}")