"""Configuration loader - reads from environment variables"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Central configuration - all settings from .env file"""
    
    # LLM Settings
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "google")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Processing Settings (tune these for your use case)
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    
    # Retrieval Settings
    TOP_K = 4
    
    @classmethod
    def validate(cls):
        """Check if all required configuration is present"""
        if cls.LLM_PROVIDER == "google" and not cls.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY is required in .env file")
        if cls.LLM_PROVIDER == "openai" and not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required in .env file")
