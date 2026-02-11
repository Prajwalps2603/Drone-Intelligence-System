from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
import shutil
from datetime import datetime
from rag.vector_database import get_vector_db

router = APIRouter(prefix="/api/upload", tags=["Document Upload"])

class UploadResponse(BaseModel):
    success: bool
    message: str
    filename: str
    document_count: int
    error: Optional[str] = None

class UploadStatusResponse(BaseModel):
    total_documents: int
    last_upload: Optional[str]
    storage_path: str

UPLOAD_DIR = "data/uploaded_documents"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/document", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document to add to the RAG knowledge base
    
    - **file**: PDF, TXT, or MD file containing drone-related information
    - Automatically processes and adds to vector database
    """
    try:
        allowed_extensions = ['.pdf', '.txt', '.md', '.csv']
        file_ext = os.path.splitext(file.filename)[1].lower()
        
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"File type {file_ext} not supported. Allowed: {', '.join(allowed_extensions)}"
            )
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_filename = f"{timestamp}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, safe_filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        try:
            vector_db = get_vector_db()
            
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            vector_db.add_documents(
                documents=[content],
                metadatas=[{
                    'source': safe_filename,
                    'upload_date': timestamp,
                    'original_filename': file.filename
                }]
            )
            
            doc_count = vector_db.count()
            
            return UploadResponse(
                success=True,
                message=f"Document '{file.filename}' successfully uploaded and indexed",
                filename=safe_filename,
                document_count=doc_count
            )
            
        except Exception as e:
            return UploadResponse(
                success=False,
                message="Document saved but indexing failed",
                filename=safe_filename,
                document_count=0,
                error=str(e)
            )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.post("/documents/batch", response_model=List[UploadResponse])
async def upload_documents_batch(files: List[UploadFile] = File(...)):
    """
    Upload multiple documents at once
    
    - **files**: List of PDF, TXT, or MD files
    """
    results = []
    for file in files:
        try:
            result = await upload_document(file)
            results.append(result)
        except Exception as e:
            results.append(UploadResponse(
                success=False,
                message=f"Failed to upload {file.filename}",
                filename=file.filename,
                document_count=0,
                error=str(e)
            ))
    return results

@router.get("/status", response_model=UploadStatusResponse)
async def get_upload_status():
    """
    Get current upload status and document count
    """
    try:
        vector_db = get_vector_db()
        doc_count = vector_db.count()
        
        uploads = os.listdir(UPLOAD_DIR) if os.path.exists(UPLOAD_DIR) else []
        last_upload = None
        if uploads:
            uploads.sort(reverse=True)
            last_upload = uploads[0].split('_')[0] + '_' + uploads[0].split('_')[1]
        
        return UploadStatusResponse(
            total_documents=doc_count,
            last_upload=last_upload,
            storage_path=UPLOAD_DIR
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Status check failed: {str(e)}")

@router.delete("/document/{filename}")
async def delete_document(filename: str):
    """
    Delete an uploaded document
    
    - **filename**: Name of the file to delete
    """
    try:
        file_path = os.path.join(UPLOAD_DIR, filename)
        if os.path.exists(file_path):
            os.remove(file_path)
            return {"success": True, "message": f"Document '{filename}' deleted"}
        else:
            raise HTTPException(status_code=404, detail="Document not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Deletion failed: {str(e)}")

@router.get("/documents")
async def list_uploaded_documents():
    """
    List all uploaded documents
    """
    try:
        uploads = []
        if os.path.exists(UPLOAD_DIR):
            for filename in os.listdir(UPLOAD_DIR):
                file_path = os.path.join(UPLOAD_DIR, filename)
                stat = os.stat(file_path)
                uploads.append({
                    'filename': filename,
                    'size_bytes': stat.st_size,
                    'upload_date': datetime.fromtimestamp(stat.st_ctime).isoformat()
                })
        return {"documents": uploads, "total": len(uploads)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Listing failed: {str(e)}")
