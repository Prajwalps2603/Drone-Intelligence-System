import google.generativeai as genai
import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from rag.vector_database import get_vector_db

load_dotenv()

class RAGService:
    """RAG Service using Google Gemini and vector database"""
    
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY", "")
        self.llm_model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")
        self.temperature = float(os.getenv("TEMPERATURE", "0.7"))
        self.max_tokens = int(os.getenv("MAX_TOKENS", "1500"))
        self.vector_db = get_vector_db()
        
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(self.llm_model)
        else:
            self.model = None
            print("⚠️ Warning: Gemini API key not configured. Using fallback responses.")
    
    def retrieve_context(self, query: str, n_results: int = 5) -> tuple[List[str], List[Dict[str, Any]]]:
        """Retrieve relevant context from vector database"""
        print(f"📖 Retrieving context for: '{query[:100]}'...")
        import sys
        sys.stdout.flush()
        
        print("   Using local embeddings for query...")
        sys.stdout.flush()
        results = self.vector_db.query(query_text=query, n_results=n_results)
        
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        
        print(f"   ✅ Found {len(documents)} relevant documents")
        sys.stdout.flush()
        
        return documents, metadatas
    
    def build_prompt(self, query: str, context_docs: List[str], metadatas: List[Dict[str, Any]]) -> str:
        """Build prompt with context for LLM"""
        context_text = ""
        
        for i, (doc, meta) in enumerate(zip(context_docs, metadatas), 1):
            source = meta.get("source", "Unknown")
            category = meta.get("category", "General")
            context_text += f"\n[Source {i}: {source} | Category: {category}]\n{doc}\n"
        
        prompt = f"""You are an expert drone intelligence assistant for India's comprehensive drone knowledge hub. You have access to detailed information about Indian drone regulations, use cases, technical specifications, and best practices.

**Context from Knowledge Base:**
{context_text}

**User Question:**
{query}

**Instructions:**
- Provide accurate, helpful answers based on the context provided
- If the context mentions specific regulations or rules, cite them precisely
- For technical questions, include specific numbers, specifications, and details
- If the answer isn't in the context, say so honestly and provide general drone knowledge
- Always prioritize safety and regulatory compliance
- Use a professional but friendly tone
- Include relevant examples from the Indian drone ecosystem when applicable

**Answer:**"""
        
        return prompt
    
    def generate_response(self, query: str) -> Dict[str, Any]:
        """Generate response using RAG pipeline"""
        print(f"\n{'='*60}")
        print(f"🚀 Starting RAG pipeline for query: '{query[:100]}'...")
        import sys
        import time
        sys.stdout.flush()
        
        query_clean = query.strip().lower()
        
        greetings = ["hi", "hello", "hey", "hii", "hai", "helo", "hola"]
        if query_clean in greetings:
            print("⚡ Fast path: Greeting detected, instant reply")
            sys.stdout.flush()
            return {
                "answer": "👋 Hi! I'm your Drone Intelligence Assistant. Ask me anything about:\n\n✈️ Indian drone regulations (DGCA rules)\n🔋 Flight time calculations\n💰 Business opportunities\n📊 Technical specifications\n\nWhat would you like to know?",
                "sources": [],
                "context_used": False,
                "model": "instant-greeting"
            }
        
        simple_queries = ["who are you", "what can you do", "help", "what is this"]
        if any(sq in query_clean for sq in simple_queries):
            print("⚡ Fast path: Simple query detected")
            sys.stdout.flush()
            return {
                "answer": "I'm an AI assistant specialized in Indian drone intelligence. I can help you with:\n\n📋 **Regulations**: DGCA rules, registration, licenses\n🚁 **Use Cases**: Agriculture, surveillance, delivery\n💡 **Business**: ROI calculations, opportunities\n🔧 **Technical**: Flight time, specifications\n\nAsk me anything specific!",
                "sources": [],
                "context_used": False,
                "model": "instant-help"
            }
        
        try:
            print("📝 Step 1: Retrieving context...")
            sys.stdout.flush()
            start_time = time.time()
            context_docs, metadatas = self.retrieve_context(query, n_results=5)
            print(f"⏱️ Context retrieval time: {time.time() - start_time:.2f}s")
            sys.stdout.flush()
            
            if not context_docs:
                return {
                    "answer": "I couldn't find relevant information in the knowledge base. Please try rephrasing your question.",
                    "sources": [],
                    "context_used": False
                }
            
            sources = [
                {
                    "text": doc[:200] + "..." if len(doc) > 200 else doc,
                    "source": meta.get("source", "Unknown"),
                    "category": meta.get("category", "General")
                }
                for doc, meta in zip(context_docs, metadatas)
            ]
            
            if self.model:
                try:
                    prompt = self.build_prompt(query, context_docs, metadatas)
                    
                    try:
                        print(f"🤖 Calling Gemini {self.llm_model}...")
                        sys.stdout.flush()
                        gemini_start = time.time()
                        
                        generation_config = genai.types.GenerationConfig(
                            temperature=self.temperature,
                            max_output_tokens=self.max_tokens,
                        )
                        
                        response = self.model.generate_content(
                            prompt,
                            generation_config=generation_config,
                            request_options={'timeout': 15}  # 15 second timeout
                        )
                        
                        print(f"⏱️ Gemini response time: {time.time() - gemini_start:.2f}s")
                        sys.stdout.flush()
                        
                        answer = response.text
                        
                        return {
                            "answer": answer,
                            "sources": sources,
                            "context_used": True,
                            "model": self.llm_model
                        }
                    except Exception as gemini_error:
                        print(f"⚠️ Gemini API failed: {gemini_error}, using context-based fallback")
                        
                except Exception as e:
                    print(f"⚠️ Gemini error: {e}, using context-based fallback")
            
            answer = self._generate_context_based_answer(query, context_docs, metadatas)
            
            return {
                "answer": answer,
                "sources": sources,
                "context_used": True,
                "model": "context-based-fallback"
            }
            
        except Exception as e:
            print(f"❌ Error generating response: {e}")
            import traceback
            traceback.print_exc()
            return {
                "answer": f"I encountered an error while processing your question. Please try again.",
                "sources": [],
                "context_used": False,
                "error": str(e)
            }
    
    def _generate_context_based_answer(self, query: str, context_docs: List[str], metadatas: List[Dict[str, Any]]) -> str:
        """Generate answer directly from retrieved context (fallback when OpenAI fails)"""
        query_lower = query.lower()
        
        answer_parts = ["Based on the retrieved information:\n"]
        
        for i, (doc, meta) in enumerate(zip(context_docs[:3], metadatas[:3]), 1):
            source = meta.get("source", "Unknown")
            answer_parts.append(f"\n**{source}:**")
            answer_parts.append(doc[:500] + "..." if len(doc) > 500 else doc)
            answer_parts.append("")
        
        answer_parts.append("\n---")
        answer_parts.append("ℹ️ *Note: Response generated from knowledge base context. For AI-enhanced answers, please resolve Gemini API quota issues.*")
        
        return "\n".join(answer_parts)
    
    def _get_fallback_response(self, query: str) -> str:
        """Provide fallback response when no context is found"""
        query_lower = query.lower()
        
        if "regulation" in query_lower or "rules" in query_lower or "dgca" in query_lower:
            return """According to Indian drone regulations (as per DGCA guidelines):

📋 **Key Regulations:**
- All drones above 250g must be registered with DGCA
- UIN (Unique Identification Number) is mandatory for commercial operations
- Maximum altitude: 120 meters (400 feet) above ground level
- No-fly zones include airports, military areas, and government buildings
- Remote Pilot License required for commercial operations

**For detailed information, please try a more specific question.**"""
        
        elif "battery" in query_lower or "flight time" in query_lower:
            return """Battery performance factors for drones:

🔋 **Key Factors:**
- Temperature affects battery efficiency (optimal: 15-30°C)
- Wind conditions reduce flight time by 15-30%
- Payload weight significantly impacts battery consumption
- Battery age and charge cycles affect performance

**For specific calculations, please ask about particular scenarios.**"""
        
        else:
            return """Hello! I'm your drone intelligence assistant. I can help you with:

✈️ **Indian drone regulations and compliance**
🔋 **Flight time calculations and optimization**
💰 **ROI analysis for drone operations**
📊 **Technical specifications and requirements**

Please ask me a specific question about drones, regulations, or operations!"""

rag_service = None

def get_rag_service() -> RAGService:
    """Get or create RAG service instance"""
    global rag_service
    if rag_service is None:
        rag_service = RAGService()
    return rag_service
