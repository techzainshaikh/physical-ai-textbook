# Data Model: Physical AI & Humanoid Robotics — AI-Native Technical Textbook

## Entities

### Textbook Chapter
- **Fields**: 
  - id (string, unique)
  - title (string)
  - number (integer)
  - content (markdown string)
  - learningObjectives (array of strings)
  - codeExamples (array of objects with language and code)
  - realWorldApplications (array of strings)
  - exercises (array of objects with prompt and solution)
  - createdAt (datetime)
  - updatedAt (datetime)
- **Relationships**: One-to-many with UserProgress, ContentChunk
- **Validation**: Title and content required, number must be 1-8

### Content Chunk
- **Fields**:
  - id (string, unique)
  - chapterId (string, foreign key)
  - content (string)
  - embedding (vector array)
  - createdAt (datetime)
  - updatedAt (datetime)
- **Relationships**: Many-to-one with TextbookChapter
- **Validation**: chapterId must reference valid chapter, content required

### User
- **Fields**:
  - id (string, unique)
  - email (string)
  - name (string)
  - hardwareBackground (string, optional)
  - softwareBackground (string, optional)
  - learningPathPreference (string, "beginner"|"intermediate"|"advanced")
  - createdAt (datetime)
  - updatedAt (datetime)
- **Relationships**: One-to-many with UserProgress
- **Validation**: Email must be valid email format

### User Progress
- **Fields**:
  - id (string, unique)
  - userId (string, foreign key)
  - chapterId (string, foreign key)
  - completed (boolean)
  - completionPercentage (float)
  - lastAccessed (datetime)
  - createdAt (datetime)
  - updatedAt (datetime)
- **Relationships**: Many-to-one with User and TextbookChapter
- **Validation**: userId and chapterId must reference valid entries

### Personalization Setting
- **Fields**:
  - id (string, unique)
  - userId (string, foreign key, nullable for anonymous users)
  - hardwarePath (string, "rtx-workstation"|"jetson"|"cloud"|"any")
  - languagePreference (string, "en"|"ur")
  - createdAt (datetime)
  - updatedAt (datetime)
- **Relationships**: Many-to-one with User (optional)
- **Validation**: hardwarePath must be one of allowed values

### RAG Interaction
- **Fields**:
  - id (string, unique)
  - userId (string, foreign key, nullable)
  - question (string)
  - answer (string)
  - sources (array of strings, references to content chunks)
  - createdAt (datetime)
- **Relationships**: Many-to-one with User (optional)
- **Validation**: question and answer required