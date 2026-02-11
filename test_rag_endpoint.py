"""Test RAG endpoint directly"""
import requests
import time

print("🧪 Testing RAG endpoint directly...\n")

try:
    start = time.time()
    
    response = requests.post(
        "http://localhost:8000/api/chat/message",
        json={"message": "What are DGCA drone rules?"},
        timeout=90
    )
    
    elapsed = time.time() - start
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Success! Response time: {elapsed:.2f}s\n")
        print(f"Answer: {data.get('answer', 'N/A')[:200]}...")
        print(f"\nSources: {data.get('sources', [])}")
    else:
        print(f"❌ Error {response.status_code}: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend!")
    print("💡 Start backend: uvicorn api.main:app --reload --port 8000")
    
except requests.exceptions.Timeout:
    print("❌ Request timed out after 90 seconds!")
    print("💡 Check backend terminal for errors")
    
except Exception as e:
    print(f"❌ Error: {e}")
