from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import asyncio
import random
from datetime import datetime

from api.routes.compliance import router as compliance_router
from api.routes.flight_time import router as flight_router
from api.routes.drones import router as drone_router
from api.routes.regulations import router as regulation_router
from api.routes.roi import router as roi_router
from api.routes.chat import router as chat_router
from api.routes.upload import router as upload_router
from api.routes.analytics import router as analytics_router

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    """Initialize RAG system and load knowledge base"""
    print("🚀 Initializing RAG system...")
    import sys
    sys.stdout.flush()
    try:
        from rag.rag_service import get_rag_service
        from rag.vector_database import get_vector_db
        from rag.ingest_data import ingest_drone_knowledge
        import threading
        
        print("📊 Getting vector database...")
        sys.stdout.flush()
        vector_db = get_vector_db()
        print("✅ Vector database obtained")
        sys.stdout.flush()
        
        # Check if database is empty and auto-ingest if needed
        stats = vector_db.get_collection_stats()
        doc_count = stats.get("total_documents", 0)
        print(f"📊 Current document count: {doc_count}")
        sys.stdout.flush()
        
        if doc_count == 0:
            print("📥 Database is empty - starting auto-ingestion...")
            sys.stdout.flush()
            ingest_drone_knowledge()
            # Refresh stats after ingestion
            stats = vector_db.get_collection_stats()
            doc_count = stats.get("total_documents", 0)
            print(f"✅ Auto-ingestion complete! Document count: {doc_count}")
            sys.stdout.flush()
        else:
            print(f"✅ Database already has {doc_count} documents")
            sys.stdout.flush()
        
        print("🤖 Getting RAG service...")
        sys.stdout.flush()
        rag_service = get_rag_service()
        print("✅ RAG service obtained")
        sys.stdout.flush()
        
        print("✅ RAG system initialized successfully!")
        sys.stdout.flush()
    except Exception as e:
        print(f"⚠️ Warning: RAG system initialization failed: {e}")
        print("   Chat features will work in fallback mode")
        import traceback
        traceback.print_exc()
        sys.stdout.flush()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost",
        "http://localhost:80",
        "http://localhost:3000",
        "http://localhost:3001",  # Alternative React dev server port
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"✅ WebSocket client connected. Total connections: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            print(f"🔴 WebSocket client disconnected. Total connections: {len(self.active_connections)}")

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

app.include_router(drone_router)
app.include_router(regulation_router)
app.include_router(roi_router)
app.include_router(flight_router)
app.include_router(compliance_router)
app.include_router(chat_router)
app.include_router(upload_router)
app.include_router(analytics_router)


@app.get("/")
def home():
    return {"message": "Drone Intelligence System running"}


@app.get("/health")
def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Drone Intelligence System API"
    }


@app.get("/api/profile")
def get_profile():
    """Get user profile information"""
    return {
        "name": "Prajwal M P",
        "role": "Drone Intelligence Admin",
        "email": "prajwal@example.com",
        "initials": "PM",
        "badge": "Pro Member"
    }


@app.get("/api/dashboard")
def dashboard_stats():
    """Get dashboard statistics"""
    return {
        "missions": 1248,
        "drones": 36,
        "compliance": 98,
        "revenue": 460000,
        "queries": 127,
        "calculations": 43,
        "reports": 18
    }


@app.websocket("/ws/kpi")
async def websocket_kpi(websocket: WebSocket):
    """WebSocket endpoint for live KPI updates"""
    await manager.connect(websocket)
    
    kpi_data = {
        "missions": 1248,
        "drones": 36,
        "compliance": 98,
        "revenue": 460000,
        "queries": 127,
        "calculations": 43,
        "reports": 18,
        "active_drones": 12,
        "missions_today": 8,
        "alerts": []
    }
    
    try:
        while True:
            change_type = random.choice(['mission', 'drone', 'calculation', 'alert', 'compliance'])
            
            if change_type == 'mission':
                kpi_data["missions"] += 1
                kpi_data["missions_today"] += 1
                kpi_data["alerts"].append({
                    "type": "mission_start",
                    "message": f"🚁 New mission started - Mission #{kpi_data['missions']}",
                    "timestamp": datetime.now().isoformat()
                })
            elif change_type == 'drone':
                kpi_data["active_drones"] = random.randint(8, 15)
                kpi_data["alerts"].append({
                    "type": "drone_status",
                    "message": f"✈️ Active drones updated: {kpi_data['active_drones']}",
                    "timestamp": datetime.now().isoformat()
                })
            elif change_type == 'calculation':
                kpi_data["calculations"] += 1
                kpi_data["queries"] += random.randint(0, 2)
            elif change_type == 'alert':
                alert_messages = [
                    "⚠️ Weather condition changed - Wind speed increased",
                    "✅ All drones passed compliance check",
                    "📊 Daily report generated",
                    "🔋 Battery optimization suggestion available"
                ]
                kpi_data["alerts"].append({
                    "type": "system_alert",
                    "message": random.choice(alert_messages),
                    "timestamp": datetime.now().isoformat()
                })
            elif change_type == 'compliance':
                kpi_data["compliance"] = random.randint(95, 100)
                kpi_data["reports"] += random.randint(0, 1)
            
            kpi_data["alerts"] = kpi_data["alerts"][-5:]
            
            await websocket.send_json({
                "type": "kpi_update",
                "data": kpi_data,
                "timestamp": datetime.now().isoformat()
            })
            
            await asyncio.sleep(random.randint(3, 8))
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Client disconnected from KPI WebSocket")
    except Exception as e:
        print(f"WebSocket error: {e}")
        manager.disconnect(websocket)
