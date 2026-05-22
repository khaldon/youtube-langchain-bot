"""FastAPI application entry point"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router
from utils.config import Config

# Validate configuration on startup
Config.validate()

# Create FastAPI app
app = FastAPI(
    title="YouTube Chatbot API",
    description="Ask questions about your YouTube videos",
    version="1.0.0"
)

# Enable CORS for any frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": "YouTube Chatbot API",
        "docs": "/docs",
        "endpoints": [
            "POST /api/v1/load_video",
            "POST /api/v1/ask",
            "GET /api/v1/status"
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
