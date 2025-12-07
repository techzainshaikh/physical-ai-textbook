from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from .routes import chatbot, personalization, progress
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app instance
app = FastAPI(
    title="Physical AI & Humanoid Robotics Textbook API",
    description="API for the Physical AI & Humanoid Robotics textbook project",
    version="0.1.0"
)

# Add security middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add trusted host middleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["*"])  # In production, specify exact hosts

# Include API routes
app.include_router(chatbot.router, prefix="/api", tags=["chatbot"])
app.include_router(personalization.router, prefix="/api", tags=["personalization"])
app.include_router(progress.router, prefix="/api", tags=["progress"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Physical AI & Humanoid Robotics Textbook API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Add shutdown event to close database connections properly
@app.on_event("shutdown")
async def shutdown_event():
    # In a real application, you would clean up resources here
    print("Shutting down...")