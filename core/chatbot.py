"""RAG Chatbot using LangChain"""

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser
from utils.config import Config

class YouTubeChatbot:
    """Chatbot that answers questions from YouTube transcripts"""
    
    def __init__(self, processor):
        self.processor = processor
        
        # Initialize the LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=0.7
        )
        
        # Create the prompt template
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful assistant answering questions about YouTube videos.

Context from the videos:
{context}

Instructions:
- Answer based ONLY on the context above
- If you don't know, say "I couldn't find that in the videos"
- Be concise and helpful
"""),
            ("human", "{question}")
        ])
        
        # Build the RAG chain
        self.chain = (
            {"context": self._retrieve, "question": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | StrOutputParser()
        )
    
    def _retrieve(self, question: str):
        """Retrieve relevant context for the question"""
        results = self.processor.search(question)
        if not results:
            return "No relevant content found."
        
        # Format context with relevance scores
        context_parts = []
        for doc, score in results[:Config.TOP_K]:
            context_parts.append(f"[Relevance: {score:.2f}]\n{doc.page_content}")
        
        return "\n\n---\n\n".join(context_parts)
    
    def ask(self, question: str) -> str:
        """Ask a question and get an answer"""
        return self.chain.invoke(question)
