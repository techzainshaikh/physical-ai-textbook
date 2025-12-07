from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class PersonalizationSetting(Base):
    __tablename__ = "personalization_settings"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=True)  # Foreign key to User (nullable for anonymous users)
    hardware_path = Column(String)  # "rtx-workstation"|"jetson"|"cloud"|"any"
    language_preference = Column(String)  # "en"|"ur"
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)