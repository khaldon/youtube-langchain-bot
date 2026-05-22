
"""YouTube transcript loader"""

from youtube_transcript_api import YouTubeTranscriptApi
from typing import List, Dict


class YouTubeLoader:
    """Simple loader for YouTube transcripts"""

    @staticmethod
    def load(video_url: str):
        """Load transcript from any YouTube URL"""
        # Extract video ID from URL
        video_id = video_url.split("v=")[-1].split("&")[0]
        # Fetch transcript
        transcript = YouTubeTranscriptApi()
        transcript = transcript.fetch(video_id)
        return transcript
