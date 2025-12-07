from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from datetime import datetime
from ..models.user_progress import UserProgress
from ..models.user import User

class ProgressTrackingService:
    def __init__(self, db: Session):
        self.db = db

    def get_user_progress(self, user_id: str, chapter_id: str) -> Dict[str, Any]:
        """
        Get user progress for a specific chapter
        """
        progress = self.db.query(UserProgress).filter(
            UserProgress.user_id == user_id,
            UserProgress.chapter_id == chapter_id
        ).first()
        
        if progress:
            return {
                "chapterId": progress.chapter_id,
                "userId": progress.user_id,
                "completed": progress.completed,
                "completionPercentage": progress.completion_percentage,
                "lastAccessed": progress.last_accessed.isoformat() if progress.last_accessed else None
            }
        else:
            # Return default values if no progress record exists
            return {
                "chapterId": chapter_id,
                "userId": user_id,
                "completed": False,
                "completionPercentage": 0.0,
                "lastAccessed": None
            }

    def update_user_progress(self, user_id: str, chapter_id: str, 
                           completed: bool, completion_percentage: float) -> bool:
        """
        Update user progress for a specific chapter
        """
        # Look for existing progress record
        progress = self.db.query(UserProgress).filter(
            UserProgress.user_id == user_id,
            UserProgress.chapter_id == chapter_id
        ).first()
        
        if progress:
            # Update existing record
            progress.completed = completed
            progress.completion_percentage = completion_percentage
            progress.last_accessed = datetime.utcnow()
        else:
            # Create new progress record
            new_progress = UserProgress(
                id=f"{user_id}_{chapter_id}_{int(datetime.utcnow().timestamp())}",
                user_id=user_id,
                chapter_id=chapter_id,
                completed=completed,
                completion_percentage=completion_percentage,
                last_accessed=datetime.utcnow(),
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            self.db.add(new_progress)
        
        try:
            self.db.commit()
            return True
        except Exception:
            self.db.rollback()
            return False

    def calculate_overall_progress(self, user_id: str) -> float:
        """
        Calculate the overall progress percentage for a user
        """
        all_progress = self.db.query(UserProgress).filter(
            UserProgress.user_id == user_id
        ).all()
        
        if not all_progress:
            return 0.0
        
        total_percentage = sum(p.completion_percentage for p in all_progress)
        return total_percentage / len(all_progress)

    def get_chapter_exercises_completed(self, user_id: str, chapter_id: str) -> Dict[str, Any]:
        """
        Get information about exercises completed in a chapter
        """
        # This would typically integrate with an exercise tracking system
        # For now, we'll return a basic structure indicating progress
        progress = self.get_user_progress(user_id, chapter_id)
        
        # In a full implementation, this would connect with an exercise tracking system
        return {
            "chapterId": chapter_id,
            "userId": user_id,
            "totalExercises": 10,  # This would come from chapter metadata
            "completedExercises": int(progress["completionPercentage"] * 0.1),  # Simplified calculation
            "assessmentScore": 0.0  # Would come from actual assessment results
        }