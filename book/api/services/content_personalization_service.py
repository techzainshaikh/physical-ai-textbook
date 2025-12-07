import os
from typing import List, Dict, Any
from ..services.personalization_service import PersonalizationService

class ContentPersonalizationService:
    def __init__(self, personalization_service: PersonalizationService):
        self.personalization_service = personalization_service

    def personalize_chapter_content(self, chapter_content: str, user_id: str = None) -> str:
        """
        Modify chapter content based on user preferences
        """
        user_prefs = self.personalization_service.get_user_preferences(user_id)
        
        # This is a simplified example - in reality, this would be more sophisticated
        # For example, it might replace certain sections with more/less detailed explanations
        # based on the user's experience level, or highlight examples relevant to their
        # hardware setup
        
        # For now, we'll just add a header indicating the user's preferences
        personalization_header = f"<!-- Personalized for: Level={user_prefs['learning_path_preference']}, Hardware={user_prefs['hardware_path']}, Language={user_prefs['language_preference']} -->\n"
        
        return personalization_header + chapter_content

    def filter_exercises_by_preferences(self, exercises: List[Dict], user_id: str = None) -> List[Dict]:
        """
        Filter exercises based on user preferences
        """
        user_prefs = self.personalization_service.get_user_preferences(user_id)
        
        # Filter exercises based on learning path
        if user_prefs["learning_path_preference"] == "beginner":
            # Only include beginner-friendly exercises
            filtered_exercises = [
                ex for ex in exercises 
                if ex.get("difficulty", "beginner") in ["beginner", "intermediate"]
            ]
        elif user_prefs["learning_path_preference"] == "advanced":
            # Include all exercises
            filtered_exercises = exercises
        else:  # intermediate
            # Include intermediate and beginner exercises
            filtered_exercises = [
                ex for ex in exercises 
                if ex.get("difficulty", "beginner") in ["beginner", "intermediate"]
            ]
        
        # Could also filter based on hardware preferences here
        filtered_exercises = [
            ex for ex in filtered_exercises
            if self._matches_hardware_preference(ex, user_prefs)
        ]
        
        return filtered_exercises

    def _matches_hardware_preference(self, exercise: Dict, user_prefs: Dict) -> bool:
        """
        Check if an exercise matches the user's hardware preferences
        """
        required_hardware = exercise.get("required_hardware", "any")
        if required_hardware == "any":
            return True
        return required_hardware == user_prefs["hardware_path"]