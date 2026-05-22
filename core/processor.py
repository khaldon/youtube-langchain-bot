"""Process transcripts into searchable vectors using LangChain"""

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from typing import List
from utils.config import Config

class TranscriptProcessor:
    """Convert transcripts to vector database for searching"""
    
    def __init__(self):
        # Setup embeddings using Google's model
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=Config.GOOGLE_API_KEY
        )
        
        # Setup text splitter for chunking
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP,
            separators=["\n\n", "\n", " ", ""]
        )
        
        self.vector_store = None
    
    def process_transcript(self, transcript: List[Dict], video_id: str):
        """Process and store a transcript"""
        # Combine all text entries
        full_text = " ".join([entry['text'] for entry in transcript])
        
        # Split into chunks
        chunks = self.text_splitter.split_text(full_text)
        
        # Add metadata for tracking sources
        metadatas = [{"video_id": video_id, "chunk": i} for i in range(len(chunks))]
        
        # Create or add to vector store
        if self.vector_store is None:
            self.vector_store = Chroma.from_texts(
                texts=chunks,
                embedding=self.embeddings,
                metadatas=metadatas,
                persist_directory="./chroma_db"
            )
        else:
            self.vector_store.add_texts(
                texts=chunks,
                metadatas=metadatas
            )
        
        return len(chunks)
    
    def search(self, query: str, k: int = Config.TOP_K):
        """Search for relevant content"""
        if not self.vector_store:
            return []
        
        results = self.vector_store.similarity_search_with_score(query, k=k)
        return results
