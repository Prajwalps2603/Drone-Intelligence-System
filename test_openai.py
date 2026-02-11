"""Quick test to verify OpenAI API key works"""
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("❌ No API key found in .env file")
    exit(1)

print(f"✅ API key found: {api_key[:20]}...")

try:
    client = OpenAI(api_key=api_key)
    
    print("\n🧪 Testing embedding generation...")
    response = client.embeddings.create(
        input="test drone query",
        model="text-embedding-3-small"
    )
    print(f"✅ Embedding works! Vector size: {len(response.data[0].embedding)}")
    
    print("\n🧪 Testing chat completion...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Say 'API working!' in one word"}],
        max_tokens=10
    )
    print(f"✅ Chat works! Response: {response.choices[0].message.content}")
    
    print("\n🎉 OpenAI API is fully functional!")
    print("✅ Your RAG system is ready to use!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n💡 If you see 'invalid API key' error:")
    print("   1. Get a new key at https://platform.openai.com/api-keys")
    print("   2. Replace the key in .env file")
    print("   3. Ensure you have credits: https://platform.openai.com/account/billing")
