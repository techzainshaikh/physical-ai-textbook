from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class RAGInteraction(Base):
    __tablename__ = "rag_interactions"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=True)  # Foreign key to User (nullable for anonymous users)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    sources = Column(Text)  # Array of strings as JSON
    created_at = Column(DateTime, default=datetime.utcnow)