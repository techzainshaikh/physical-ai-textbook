from sqlalchemy import Column, Integer, String, Text, DateTime, ARRAY
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class TextbookChapter(Base):
    __tablename__ = "textbook_chapters"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    number = Column(Integer, nullable=False)  # Must be 1-8
    content = Column(Text, nullable=False)  # Markdown content
    learning_objectives = Column(ARRAY(String))
    code_examples = Column(Text)  # JSON string representing array of objects with language and code
    real_world_applications = Column(ARRAY(String))
    exercises = Column(Text)  # JSON string representing array of objects with prompt and solution
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)