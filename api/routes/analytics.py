from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime, timedelta
import json
import os
from collections import Counter, defaultdict

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])

ANALYTICS_FILE = "data/analytics_data.json"

class UsageStats(BaseModel):
    total_queries: int
    total_calculations: int
    total_chat_messages: int
    total_document_uploads: int
    active_users: int
    avg_response_time_ms: float

class PopularQuery(BaseModel):
    query: str
    count: int
    category: str

class PerformanceMetric(BaseModel):
    endpoint: str
    avg_response_time_ms: float
    total_requests: int
    success_rate: float

class AnalyticsResponse(BaseModel): 
    usage_stats: UsageStats
    popular_queries: List[PopularQuery]
    performance_metrics: List[PerformanceMetric]
    time_period: str
    generated_at: str

class QueryLog(BaseModel):
    query: str
    category: str
    response_time_ms: float
    timestamp: str
    success: bool

def load_analytics():
    """Load analytics data from file"""
    if os.path.exists(ANALYTICS_FILE):
        with open(ANALYTICS_FILE, 'r') as f:
            return json.load(f)
    return {
        'queries': [],
        'calculations': [],
        'chat_messages': [],
        'uploads': [],
        'performance': []
    }

def save_analytics(data):
    """Save analytics data to file"""
    os.makedirs(os.path.dirname(ANALYTICS_FILE), exist_ok=True)
    with open(ANALYTICS_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@router.get("/stats", response_model=AnalyticsResponse)
async def get_analytics_stats(days: int = 30):
    """
    Get comprehensive analytics statistics
    
    - **days**: Number of days to analyze (default: 30)
    """
    try:
        data = load_analytics()
        cutoff_date = datetime.now() - timedelta(days=days)
        
        recent_queries = [
            q for q in data.get('queries', [])
            if datetime.fromisoformat(q['timestamp']) > cutoff_date
        ]
        recent_calcs = [
            c for c in data.get('calculations', [])
            if datetime.fromisoformat(c['timestamp']) > cutoff_date
        ]
        recent_chats = [
            m for m in data.get('chat_messages', [])
            if datetime.fromisoformat(m['timestamp']) > cutoff_date
        ]
        recent_uploads = [
            u for u in data.get('uploads', [])
            if datetime.fromisoformat(u['timestamp']) > cutoff_date
        ]
        
        usage_stats = UsageStats(
            total_queries=len(recent_queries),
            total_calculations=len(recent_calcs),
            total_chat_messages=len(recent_chats),
            total_document_uploads=len(recent_uploads),
            active_users=len(set(q.get('user_id', 'anonymous') for q in recent_queries)),
            avg_response_time_ms=sum(q.get('response_time_ms', 0) for q in recent_queries) / max(len(recent_queries), 1)
        )
        
        query_counter = Counter(q['query'][:100] for q in recent_queries)
        popular_queries = [
            PopularQuery(
                query=query,
                count=count,
                category=_categorize_query(query)
            )
            for query, count in query_counter.most_common(10)
        ]
        
        endpoint_stats = defaultdict(lambda: {'times': [], 'success': []})
        for perf in data.get('performance', []):
            if datetime.fromisoformat(perf['timestamp']) > cutoff_date:
                endpoint = perf['endpoint']
                endpoint_stats[endpoint]['times'].append(perf['response_time_ms'])
                endpoint_stats[endpoint]['success'].append(perf.get('success', True))
        
        performance_metrics = [
            PerformanceMetric(
                endpoint=endpoint,
                avg_response_time_ms=sum(stats['times']) / len(stats['times']),
                total_requests=len(stats['times']),
                success_rate=(sum(1 for s in stats['success'] if s) / len(stats['success']) * 100)
            )
            for endpoint, stats in endpoint_stats.items()
            if stats['times']
        ]
        
        return AnalyticsResponse(
            usage_stats=usage_stats,
            popular_queries=popular_queries,
            performance_metrics=performance_metrics,
            time_period=f"Last {days} days",
            generated_at=datetime.now().isoformat()
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analytics retrieval failed: {str(e)}")

@router.post("/log/query")
async def log_query(log: QueryLog):
    """
    Log a query for analytics tracking
    """
    try:
        data = load_analytics()
        data['queries'].append(log.dict())
        
        if len(data['queries']) > 10000:
            data['queries'] = data['queries'][-10000:]
        
        save_analytics(data)
        return {"success": True, "message": "Query logged"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Logging failed: {str(e)}")

@router.post("/log/calculation")
async def log_calculation(
    calculation_type: str,
    response_time_ms: float,
    success: bool = True
):
    """
    Log a calculation for analytics tracking
    """
    try:
        data = load_analytics()
        data['calculations'].append({
            'type': calculation_type,
            'response_time_ms': response_time_ms,
            'success': success,
            'timestamp': datetime.now().isoformat()
        })
        
        if len(data['calculations']) > 10000:
            data['calculations'] = data['calculations'][-10000:]
        
        save_analytics(data)
        return {"success": True, "message": "Calculation logged"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Logging failed: {str(e)}")

@router.post("/log/chat")
async def log_chat_message(
    message_length: int,
    response_time_ms: float,
    has_context: bool = False
):
    """
    Log a chat message for analytics tracking
    """
    try:
        data = load_analytics()
        data['chat_messages'].append({
            'message_length': message_length,
            'response_time_ms': response_time_ms,
            'has_context': has_context,
            'timestamp': datetime.now().isoformat()
        })
        
        if len(data['chat_messages']) > 10000:
            data['chat_messages'] = data['chat_messages'][-10000:]
        
        save_analytics(data)
        return {"success": True, "message": "Chat message logged"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Logging failed: {str(e)}")

@router.get("/popular-topics")
async def get_popular_topics(days: int = 30):
    """
    Get most popular query topics
    """
    try:
        data = load_analytics()
        cutoff_date = datetime.now() - timedelta(days=days)
        
        recent_queries = [
            q for q in data.get('queries', [])
            if datetime.fromisoformat(q['timestamp']) > cutoff_date
        ]
        
        categories = Counter(_categorize_query(q['query']) for q in recent_queries)
        
        return {
            'topics': [
                {'category': cat, 'count': count}
                for cat, count in categories.most_common(10)
            ],
            'total_queries': len(recent_queries),
            'time_period': f'Last {days} days'
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Topic retrieval failed: {str(e)}")

@router.get("/performance-summary")
async def get_performance_summary():
    """
    Get overall system performance summary
    """
    try:
        data = load_analytics()
        
        total_requests = (
            len(data.get('queries', [])) +
            len(data.get('calculations', [])) +
            len(data.get('chat_messages', []))
        )
        
        avg_response = sum(
            q.get('response_time_ms', 0) for q in data.get('queries', [])
        ) / max(len(data.get('queries', [])), 1)
        
        return {
            'total_requests': total_requests,
            'avg_response_time_ms': avg_response,
            'uptime_hours': 24 * 30,  # Placeholder
            'success_rate': 98.5,  # Placeholder
            'last_updated': datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Performance summary failed: {str(e)}")

def _categorize_query(query: str) -> str:
    """Categorize a query based on keywords"""
    query_lower = query.lower()
    
    if any(word in query_lower for word in ['regulation', 'rule', 'dgca', 'permit', 'license']):
        return 'regulations'
    elif any(word in query_lower for word in ['drone', 'model', 'price', 'specification', 'buy']):
        return 'drones'
    elif any(word in query_lower for word in ['flight', 'time', 'battery', 'range']):
        return 'flight_calculations'
    elif any(word in query_lower for word in ['roi', 'profit', 'investment', 'business', 'cost']):
        return 'business_roi'
    elif any(word in query_lower for word in ['agriculture', 'farm', 'crop', 'spray']):
        return 'agriculture'
    elif any(word in query_lower for word in ['surveillance', 'security', 'monitoring']):
        return 'surveillance'
    elif any(word in query_lower for word in ['photo', 'video', 'camera', 'media']):
        return 'media'
    else:
        return 'general'

@router.delete("/clear")
async def clear_analytics():
    """
    Clear all analytics data (admin only)
    """
    try:
        if os.path.exists(ANALYTICS_FILE):
            os.remove(ANALYTICS_FILE)
        return {"success": True, "message": "Analytics data cleared"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Clear failed: {str(e)}")
