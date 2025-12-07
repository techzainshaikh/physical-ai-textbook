from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
from datetime import datetime
import uuid
from ..models.personalization_setting import PersonalizationSetting

class PersonalizationService:
    def __init__(self, db: Session):
        self.db = db

    def get_user_preferences(self, user_id: Optional[str]) -> Dict[str, Any]:
        """
        Get user preferences, with defaults for anonymous users
        """
        if user_id is None:
            # For anonymous users, return default preferences
            return {
                "learning_path_preference": "beginner",
                "hardware_path": "any",
                "language_preference": "en"
            }
        
        # Look up user preferences
        settings = self.db.query(PersonalizationSetting).filter(
            PersonalizationSetting.user_id == user_id
        ).first()
        
        if settings:
            return {
                "learning_path_preference": getattr(settings, 'learning_path_preference', 'beginner'),
                "hardware_path": settings.hardware_path,
                "language_preference": settings.language_preference
            }
        else:
            # Return default preferences if none exist
            return {
                "learning_path_preference": "beginner",
                "hardware_path": "any",
                "language_preference": "en"
            }

    def update_user_preferences(self, user_id: Optional[str], 
                               learning_path: Optional[str] = None,
                               hardware_path: Optional[str] = None,
                               language_preference: Optional[str] = None) -> bool:
        """
        Update user preferences
        """
        # For anonymous users, we might want to handle this differently
        # For now, we'll just return true for anonymous users
        if user_id is None:
            return True
        
        # Find existing settings or create new ones
        settings = self.db.query(PersonalizationSetting).filter(
            PersonalizationSetting.user_id == user_id
        ).first()
        
        if settings:
            # Update existing settings
            if learning_path is not None:
                settings.learning_path_preference = learning_path
            if hardware_path is not None:
                settings.hardware_path = hardware_path
            if language_preference is not None:
                settings.language_preference = language_preference
            settings.updated_at = datetime.utcnow()
        else:
            # Create new settings
            from datetime import datetime
            new_settings = PersonalizationSetting(
                id=str(uuid.uuid4()),
                user_id=user_id,
                learning_path_preference=learning_path or "beginner",
                hardware_path=hardware_path or "any",
                language_preference=language_preference or "en",
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            self.db.add(new_settings)
        
        try:
            self.db.commit()
            return True
        except Exception:
            self.db.rollback()
            return False

    def filter_content_by_preferences(self, content_list: list, user_id: Optional[str]) -> list:
        """
        Filter content based on user preferences
        """
        user_prefs = self.get_user_preferences(user_id)
        
        filtered_content = []
        for item in content_list:
            # This is a simplified example - in reality, this would be more complex
            # based on the content's metadata and user preferences
            should_include = True
            
            # Example filters based on preferences:
            # 1. Filter by difficulty level
            if user_prefs["learning_path_preference"] == "beginner" and item.get("difficulty", "") == "advanced":
                should_include = False
            elif user_prefs["learning_path_preference"] == "advanced" and item.get("difficulty", "") == "beginner":
                # An advanced user might still want to see beginner content, so this is optional
                pass
            
            # 2. Filter by hardware path if applicable
            if user_prefs["hardware_path"] != "any" and item.get("required_hardware", "any") != "any":
                if user_prefs["hardware_path"] != item.get("required_hardware"):
                    should_include = False
            
            if should_include:
                filtered_content.append(item)
        
        return filtered_content