"""API request and response models"""

from pydantic import BaseModel, HttpUrl
from typing import Optional

class LoadVideoRequest(BaseModel):
    """Request to load a YouTube video"""
    url: HttpUrl

class QuestionRequest(BaseModel):
    """Request to ask a question"""
    question: str

class QuestionResponse(BaseModel):
    """Response with answer"""
    answer: str
    sources: Optional[list] = None

class StatusResponse(BaseModel):
    """System status response"""
    status: str
    chunks_count: int
