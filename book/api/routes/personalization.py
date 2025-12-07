from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from ...database.database import get_db
from ...models.personalization_setting import PersonalizationSetting

router = APIRouter()

# Request model
class PersonalizationSettingsRequest(BaseModel):
    userId: Optional[str] = None  # Can be None for anonymous users
    learningPathPreference: str  # "beginner", "intermediate", "advanced"
    hardwarePath: str  # "rtx-workstation", "jetson", "cloud", "any"
    languagePreference: str  # "en", "ur"

# Response model
class PersonalizationSettingsResponse(BaseModel):
    status: str
    settingsId: str

@router.post("/personalization/settings", response_model=PersonalizationSettingsResponse)
async def update_personalization_settings(request: PersonalizationSettingsRequest, db: Session = Depends(get_db)):
    """
    Update user personalization settings for learning path and hardware preferences.
    """
    try:
        # Validate input values
        valid_learning_paths = ["beginner", "intermediate", "advanced"]
        valid_hardware_paths = ["rtx-workstation", "jetson", "cloud", "any"]
        valid_languages = ["en", "ur"]
        
        if request.learningPathPreference not in valid_learning_paths:
            raise HTTPException(status_code=400, detail=f"Invalid learning path. Must be one of: {valid_learning_paths}")
        
        if request.hardwarePath not in valid_hardware_paths:
            raise HTTPException(status_code=400, detail=f"Invalid hardware path. Must be one of: {valid_hardware_paths}")
            
        if request.languagePreference not in valid_languages:
            raise HTTPException(status_code=400, detail=f"Invalid language. Must be one of: {valid_languages}")
        
        # Generate a new ID for the settings record
        settings_id = str(uuid.uuid4())
        
        # Check if settings already exist for this user
        existing_settings = db.query(PersonalizationSetting).filter(
            PersonalizationSetting.user_id == request.userId
        ).first()
        
        if existing_settings:
            # Update existing settings
            existing_settings.hardware_path = request.hardwarePath
            existing_settings.language_preference = request.languagePreference
            existing_settings.updated_at = datetime.utcnow()
            db.commit()
            settings_id = existing_settings.id
        else:
            # Create new settings record
            settings = PersonalizationSetting(
                id=settings_id,
                user_id=request.userId,
                hardware_path=request.hardwarePath,
                language_preference=request.languagePreference,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            db.add(settings)
            db.commit()
        
        return PersonalizationSettingsResponse(
            status="success",
            settingsId=settings_id
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error updating personalization settings: {str(e)}")

# Get settings model
class GetPersonalizationSettingsResponse(BaseModel):
    userId: Optional[str]
    learningPathPreference: Optional[str]
    hardwarePath: str
    languagePreference: str

@router.get("/personalization/settings", response_model=GetPersonalizationSettingsResponse)
async def get_personalization_settings(userId: Optional[str] = None, db: Session = Depends(get_db)):
    """
    Get user personalization settings.
    """
    try:
        # Look up settings by user ID
        settings = db.query(PersonalizationSetting).filter(
            PersonalizationSetting.user_id == userId
        ).first()
        
        if not settings:
            # Return default settings if none exist
            return GetPersonalizationSettingsResponse(
                userId=userId,
                learningPathPreference="beginner",  # Default value
                hardwarePath="any",  # Default value
                languagePreference="en"  # Default value
            )
        
        # Return existing settings
        return GetPersonalizationSettingsResponse(
            userId=settings.user_id,
            learningPathPreference=None,  # Will be implemented as part of user preferences
            hardwarePath=settings.hardware_path,
            languagePreference=settings.language_preference
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving personalization settings: {str(e)}")