"""API endpoints"""

from fastapi import APIRouter, HTTPException
from core.loader import YouTubeLoader
from core.processor import TranscriptProcessor
from core.chatbot import YouTubeChatbot
from models.schemas import *

router = APIRouter()

# Global instances (in production, use dependency injection)
processor = TranscriptProcessor()
chatbot = None

@router.post("/load_video", response_model=StatusResponse)
async def load_video(request: LoadVideoRequest):
    """Load a YouTube video into the system"""
    try:
        # Load transcript
        loader = YouTubeLoader()
        transcript = loader.load(str(request.url))
        
        # Process and store
        video_id = str(request.url).split("v=")[-1].split("&")[0]
        chunks = processor.process_transcript(transcript, video_id)
        
        # Initialize chatbot if needed
        global chatbot
        if chatbot is None:
            chatbot = YouTubeChatbot(processor)
        
        return StatusResponse(
            status="success",
            chunks_count=chunks
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """Ask a question about loaded videos"""
    if chatbot is None:
        raise HTTPException(
            status_code=400, 
            detail="No videos loaded. Please load a video first."
        )
    
    answer = chatbot.ask(request.question)
    return QuestionResponse(answer=answer)

@router.get("/status")
async def get_status():
    """Get system status"""
    return {
        "status": "ready" if chatbot else "no_videos",
        "chunks": processor.vector_store._collection.count() if processor.vector_store else 0
    }
