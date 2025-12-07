from fastapi import APIRouter, Depends, HTTPException, Path
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.orm import Session
import uuid
from datetime import datetime

from ...database.database import get_db
from ...models.user_progress import UserProgress

router = APIRouter()

# Request model for updating progress
class UpdateProgressRequest(BaseModel):
    userId: str
    completed: bool
    completionPercentage: float

# Response model for getting progress
class GetProgressResponse(BaseModel):
    chapterId: str
    userId: str
    completed: bool
    completionPercentage: float
    lastAccessed: Optional[str]

# Response model for update progress
class UpdateProgressResponse(BaseModel):
    status: str
    progressId: str

@router.get("/chapters/{chapter_id}/progress", response_model=GetProgressResponse)
async def get_chapter_progress(
    chapter_id: str = Path(..., title="The ID of the chapter"),
    userId: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get user progress for a specific chapter.
    """
    if userId is None:
        raise HTTPException(status_code=400, detail="userId is required")
    
    try:
        progress = db.query(UserProgress).filter(
            UserProgress.user_id == userId,
            UserProgress.chapter_id == chapter_id
        ).first()
        
        if progress:
            return GetProgressResponse(
                chapterId=progress.chapter_id,
                userId=progress.user_id,
                completed=progress.completed,
                completionPercentage=progress.completion_percentage,
                lastAccessed=progress.last_accessed.isoformat() if progress.last_accessed else None
            )
        else:
            # Return default progress values if no record exists
            return GetProgressResponse(
                chapterId=chapter_id,
                userId=userId,
                completed=False,
                completionPercentage=0.0,
                lastAccessed=None
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving progress: {str(e)}")

@router.put("/chapters/{chapter_id}/progress", response_model=UpdateProgressResponse)
async def update_chapter_progress(
    request: UpdateProgressRequest,
    chapter_id: str = Path(..., title="The ID of the chapter"),
    db: Session = Depends(get_db)
):
    """
    Update user progress for a specific chapter.
    """
    try:
        # Validate input
        if not (0 <= request.completionPercentage <= 100):
            raise HTTPException(status_code=400, detail="completionPercentage must be between 0 and 100")
        
        # Look for existing progress record
        progress = db.query(UserProgress).filter(
            UserProgress.user_id == request.userId,
            UserProgress.chapter_id == chapter_id
        ).first()
        
        progress_id = None
        
        if progress:
            # Update existing record
            progress.completed = request.completed
            progress.completion_percentage = request.completionPercentage
            progress.last_accessed = datetime.utcnow()
            progress_id = progress.id
        else:
            # Create new progress record
            progress_id = str(uuid.uuid4())
            new_progress = UserProgress(
                id=progress_id,
                user_id=request.userId,
                chapter_id=chapter_id,
                completed=request.completed,
                completion_percentage=request.completionPercentage,
                last_accessed=datetime.utcnow(),
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            db.add(new_progress)
        
        db.commit()
        
        return UpdateProgressResponse(
            status="success",
            progressId=progress_id
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error updating progress: {str(e)}")