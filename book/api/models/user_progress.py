from sqlalchemy import Column, String, Boolean, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True)  # Foreign key to User
    chapter_id = Column(String, index=True)  # Foreign key to TextbookChapter
    completed = Column(Boolean, default=False)
    completion_percentage = Column(Float)
    last_accessed = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)