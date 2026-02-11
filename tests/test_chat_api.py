"""Tests for chat/RAG API"""
import pytest
from fastapi import status

def test_chat_health(client):
    """Test chat health check endpoint"""
    response = client.get("/api/chat/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "status" in data
    assert "vector_db_docs" in data
    assert "openai_configured" in data

def test_chat_greeting(client):
    """Test chat with simple greeting"""
    message = {"message": "hi", "conversation_history": []}
    response = client.post("/api/chat/message", json=message)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "answer" in data
    assert "sources" in data
    assert "context_used" in data
    assert len(data["answer"]) > 0

def test_chat_simple_query(client):
    """Test chat with simple help query"""
    message = {"message": "what can you do", "conversation_history": []}
    response = client.post("/api/chat/message", json=message)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "answer" in data
    assert isinstance(data["sources"], list)

def test_chat_empty_message(client):
    """Test chat with empty message"""
    message = {"message": "", "conversation_history": []}
    response = client.post("/api/chat/message", json=message)
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST, status.HTTP_422_UNPROCESSABLE_ENTITY]

@pytest.mark.skipif(True, reason="Requires OpenAI API key and takes time")
def test_chat_complex_query(client):
    """Test chat with complex RAG query (skipped by default)"""
    message = {
        "message": "What are the DGCA regulations for commercial drone operations?",
        "conversation_history": []
    }
    response = client.post("/api/chat/message", json=message, timeout=60)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "answer" in data
    assert len(data["sources"]) > 0
    assert data["context_used"] == True
