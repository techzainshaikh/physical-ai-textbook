from sqlalchemy import Column, String, Text, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class ContentChunk(Base):
    __tablename__ = "content_chunks"

    id = Column(String, primary_key=True, index=True)
    chapter_id = Column(String, index=True)  # Foreign key to TextbookChapter
    content = Column(Text, nullable=False)
    embedding = Column(Text)  # Vector array as JSON string
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)