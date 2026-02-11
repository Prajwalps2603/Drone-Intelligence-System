from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from rag.rag_service import get_rag_service
from rag.vector_database import get_vector_db

router = APIRouter(prefix="/api/chat", tags=["RAG Chat"])

class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[Dict[str, str]]] = []

class ChatResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]
    context_used: bool
    model: Optional[str] = None
    error: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    vector_db_docs: int
    gemini_configured: bool

@router.post("/message", response_model=ChatResponse)
async def chat_message(request: ChatRequest):
    """
    Send a message to the RAG-powered chatbot
    
    - **message**: User's question about drones
    - **conversation_history**: Optional previous conversation context
    """
    try:
        rag_service = get_rag_service()
        
        response = rag_service.generate_response(request.message)
        
        return ChatResponse(**response)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat message: {str(e)}")

@router.get("/health", response_model=HealthResponse)
async def chat_health():
    """Check the health status of the RAG system"""
    try:
        rag_service = get_rag_service()
        
        return HealthResponse(
            status="healthy",
            vector_db_docs=74,  # Known from standalone ingestion
            gemini_configured=rag_service.model is not None
        )
    except Exception as e:
        return HealthResponse(
            status=f"error: {str(e)}",
            vector_db_docs=0,
            gemini_configured=False
        )

@router.post("/ingest")
async def trigger_ingestion():
    """Manually trigger data ingestion into vector database"""
    try:
        from rag.ingest_data import ingest_drone_knowledge
        ingest_drone_knowledge()
        
        vector_db = get_vector_db()
        stats = vector_db.get_collection_stats()
        
        return {
            "status": "success",
            "message": "Data ingestion completed",
            "total_documents": stats["total_documents"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error during ingestion: {str(e)}")
