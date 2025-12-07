# RAG Chatbot API Contract

## Overview
This API provides RAG (Retrieval-Augmented Generation) services for the Physical AI & Humanoid Robotics textbook, allowing users to ask questions about textbook content and receive accurate answers based on the material.

## Endpoints

### POST /api/chatbot/query
Submit a question about textbook content and receive an answer based on the textbook material.

**Request**:
```json
{
  "query": "string - The question or text selection to get clarification on",
  "userId": "string (optional) - User ID for personalization",
  "chapterId": "string (optional) - Specific chapter to query within"
}
```

**Response**:
```json
{
  "answer": "string - Generated answer based on textbook content",
  "sources": "array of strings - References to relevant content chunks",
  "confidence": "float - Confidence score between 0 and 1"
}
```

### POST /api/personalization/settings
Update user personalization settings for learning path and hardware preferences.

**Request**:
```json
{
  "userId": "string (optional) - User ID (can be anonymous)",
  "learningPathPreference": "string - One of 'beginner', 'intermediate', 'advanced'",
  "hardwarePath": "string - One of 'rtx-workstation', 'jetson', 'cloud', 'any'",
  "languagePreference": "string - One of 'en', 'ur'"
}
```

**Response**:
```json
{
  "status": "string - Success or error message",
  "settingsId": "string - ID of the saved settings"
}
```

### GET /api/chapters/{chapterId}/progress
Get user progress for a specific chapter.

**Request**: 
- Path parameter: `chapterId` - ID of the chapter
- Query parameter: `userId` (optional) - User ID

**Response**:
```json
{
  "chapterId": "string - ID of the chapter",
  "userId": "string - User ID",
  "completed": "boolean - Whether chapter is completed",
  "completionPercentage": "float - Completion percentage",
  "lastAccessed": "string (date-time) - Last time chapter was accessed"
}
```

### PUT /api/chapters/{chapterId}/progress
Update user progress for a specific chapter.

**Request**:
- Path parameter: `chapterId` - ID of the chapter
- Body:
```json
{
  "userId": "string - User ID",
  "completed": "boolean - Whether chapter is completed",
  "completionPercentage": "float - Completion percentage"
}
```

**Response**:
```json
{
  "status": "string - Success or error message",
  "progressId": "string - ID of the progress record"
}
```