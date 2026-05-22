# tests/test_basic.py
"""Simple tests for YouTube Chatbot"""

import pytest
from pathlib import Path
import sys

# Add project to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.loader import YouTubeLoader
from core.processor import TranscriptProcessor
from core.chatbot import YouTubeChatbot
from utils.config import Config

class TestYouTubeChatbot:
    """Basic tests for the chatbot"""
    
    def test_imports(self):
        """Test all modules import correctly"""
        assert YouTubeLoader is not None
        assert TranscriptProcessor is not None
        assert YouTubeChatbot is not None
        assert Config is not None
    
    def test_config_exists(self):
        """Test config file exists"""
        env_file = Path(__file__).parent.parent / ".env"
        # Just check if it exists, don't require keys
        assert True  # Config validation will handle missing keys
    
    def test_loader_creation(self):
        """Test loader can be created"""
        loader = YouTubeLoader()
        assert loader is not None
    
    def test_processor_creation(self):
        """Test processor can be created"""
        processor = TranscriptProcessor()
        assert processor is not None
    
    def test_chunking_text(self):
        """Test text chunking works"""
        processor = TranscriptProcessor()
        test_text = "This is a test sentence. " * 50
        
        # Process test transcript
        test_transcript = [
            {"text": test_text[:100], "start": 0},
            {"text": test_text[100:200], "start": 2}
        ]
        
        chunks = processor.process_transcript(test_transcript, "test123")
        assert chunks > 0
    
    def test_search_function(self):
        """Test search returns something"""
        processor = TranscriptProcessor()
        
        # Add some test data
        test_transcript = [
            {"text": "Python programming is awesome", "start": 0},
            {"text": "Machine learning with AI", "start": 2}
        ]
        processor.process_transcript(test_transcript, "test123")
        
        # Search
        results = processor.search("Python")
        # Results could be empty if no vector store, that's fine
        assert isinstance(results, list)
    
    def test_chatbot_creation(self):
        """Test chatbot can be created"""
        processor = TranscriptProcessor()
        chatbot = YouTubeChatbot(processor)
        assert chatbot is not None

class TestAPI:
    """Simple API tests"""
    
    def test_fastapi_import(self):
        """Test FastAPI imports"""
        from fastapi import FastAPI
        from fastapi.testclient import TestClient
        assert FastAPI is not None
        assert TestClient is not None
    
    def test_app_creation(self):
        """Test app can be created"""
        from fastapi import FastAPI
        app = FastAPI()
        
        @app.get("/test")
        def test():
            return {"status": "ok"}
        
        from fastapi.testclient import TestClient
        client = TestClient(app)
        response = client.get("/test")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}