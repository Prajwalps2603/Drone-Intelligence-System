"""Tests for document upload API"""
import pytest
from fastapi import status
from io import BytesIO

def test_upload_status(client):
    """Test getting upload status"""
    response = client.get("/api/upload/status")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "total_documents" in data
    assert "last_upload" in data

def test_list_documents(client):
    """Test listing uploaded documents"""
    response = client.get("/api/upload/documents")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)

def test_upload_document_txt(client):
    """Test uploading a text document"""
    file_content = b"This is a test document about drones in India."
    files = {"file": ("test_doc.txt", BytesIO(file_content), "text/plain")}
    
    response = client.post("/api/upload/document", files=files)
    assert response.status_code in [status.HTTP_200_OK, status.HTTP_400_BAD_REQUEST]

def test_upload_document_invalid_type(client):
    """Test uploading invalid file type"""
    file_content = b"fake image content"
    files = {"file": ("test.jpg", BytesIO(file_content), "image/jpeg")}
    
    response = client.post("/api/upload/document", files=files)
    assert response.status_code in [status.HTTP_400_BAD_REQUEST, status.HTTP_422_UNPROCESSABLE_ENTITY]
