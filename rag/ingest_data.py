import os
import sys
from dotenv import load_dotenv

# Try to import OpenAI, but don't fail if not available
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("ℹ️ OpenAI not installed. Will use local embeddings.")

load_dotenv()

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.vector_database import get_vector_db
import glob

def load_text_data(file_path: str) -> str:
    """Load text data from file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:
    """Split text into overlapping chunks"""
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk.strip())
        start = end - overlap
    
    return chunks

def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for a list of texts using OpenAI"""
    if not OPENAI_AVAILABLE:
        print("⚠️ OpenAI not installed. Cannot generate OpenAI embeddings.")
        return None
        
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key:
        print("⚠️ Warning: No OpenAI API key found. Embeddings will not be generated.")
        return None
    
    try:
        client = OpenAI(api_key=api_key)
        embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
        
        print(f"🔄 Generating embeddings for {len(texts)} documents...")
        embeddings = []
        
        batch_size = 100
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            response = client.embeddings.create(
                input=batch,
                model=embedding_model
            )
            batch_embeddings = [data.embedding for data in response.data]
            embeddings.extend(batch_embeddings)
            print(f"  ✅ Generated embeddings for batch {i//batch_size + 1}/{(len(texts) + batch_size - 1)//batch_size}")
        
        print(f"✅ Successfully generated {len(embeddings)} embeddings")
        return embeddings
    except Exception as e:
        print(f"❌ Error generating embeddings: {e}")
        return None

def ingest_drone_knowledge():
    """Ingest drone knowledge base into vector database"""
    vector_db = get_vector_db()
    
    api_key = os.getenv("OPENAI_API_KEY", "")
    use_openai = OPENAI_AVAILABLE and bool(api_key)
    
    # Use absolute path relative to this file for Docker compatibility
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data", "raw")
    
    print(f"📂 Looking for data in: {data_dir}")
    print(f"📂 Directory exists: {os.path.exists(data_dir)}")
    if os.path.exists(data_dir):
        print(f"📂 Files in directory: {os.listdir(data_dir)}")
    
    documents = []
    metadatas = []
    ids = []
    doc_id = 0
    
    try:
        rules_path = os.path.join(data_dir, "india_drone_rules.txt")
        if os.path.exists(rules_path):
            rules_text = load_text_data(rules_path)
            rules_chunks = chunk_text(rules_text, chunk_size=800, overlap=150)
            
            for chunk in rules_chunks:
                documents.append(chunk)
                metadatas.append({
                    "source": "Indian Drone Rules 2021",
                    "category": "Regulations",
                    "type": "legal"
                })
                ids.append(f"doc_{doc_id}")
                doc_id += 1
            
            print(f"✅ Loaded {len(rules_chunks)} chunks from drone rules")
    except Exception as e:
        print(f"⚠️ Error loading drone rules: {e}")
    
    try:
        use_cases_path = os.path.join(data_dir, "drone_use_cases.txt")
        if os.path.exists(use_cases_path):
            use_cases_text = load_text_data(use_cases_path)
            use_cases_chunks = chunk_text(use_cases_text, chunk_size=600, overlap=100)
            
            for chunk in use_cases_chunks:
                documents.append(chunk)
                metadatas.append({
                    "source": "Drone Use Cases & Applications",
                    "category": "Applications",
                    "type": "informational"
                })
                ids.append(f"doc_{doc_id}")
                doc_id += 1
            
            print(f"✅ Loaded {len(use_cases_chunks)} chunks from use cases")
    except Exception as e:
        print(f"⚠️ Error loading use cases: {e}")
    
    try:
        benefits_path = os.path.join(data_dir, "drone_benefits.txt")
        if os.path.exists(benefits_path):
            benefits_text = load_text_data(benefits_path)
            benefits_chunks = chunk_text(benefits_text, chunk_size=600, overlap=100)
            
            for chunk in benefits_chunks:
                documents.append(chunk)
                metadatas.append({
                    "source": "Drone Benefits & Advantages",
                    "category": "Benefits",
                    "type": "informational"
                })
                ids.append(f"doc_{doc_id}")
                doc_id += 1
            
            print(f"✅ Loaded {len(benefits_chunks)} chunks from benefits")
    except Exception as e:
        print(f"⚠️ Error loading benefits: {e}")
    
    try:
        drawbacks_path = os.path.join(data_dir, "drone_drawbacks.txt")
        if os.path.exists(drawbacks_path):
            drawbacks_text = load_text_data(drawbacks_path)
            drawbacks_chunks = chunk_text(drawbacks_text, chunk_size=600, overlap=100)
            
            for chunk in drawbacks_chunks:
                documents.append(chunk)
                metadatas.append({
                    "source": "Drone Challenges & Limitations",
                    "category": "Challenges",
                    "type": "informational"
                })
                ids.append(f"doc_{doc_id}")
                doc_id += 1
            
            print(f"✅ Loaded {len(drawbacks_chunks)} chunks from drawbacks")
    except Exception as e:
        print(f"⚠️ Error loading drawbacks: {e}")
    
    try:
        business_path = os.path.join(data_dir, "drone_business_scope.txt")
        if os.path.exists(business_path):
            business_text = load_text_data(business_path)
            business_chunks = chunk_text(business_text, chunk_size=700, overlap=150)
            
            for chunk in business_chunks:
                documents.append(chunk)
                metadatas.append({
                    "source": "Drone Business Opportunities",
                    "category": "Business",
                    "type": "commercial"
                })
                ids.append(f"doc_{doc_id}")
                doc_id += 1
            
            print(f"✅ Loaded {len(business_chunks)} chunks from business scope")
    except Exception as e:
        print(f"⚠️ Error loading business scope: {e}")
    
    manual_knowledge = [
        {
            "text": "The Directorate General of Civil Aviation (DGCA) is the regulatory body for drones in India. All commercial drone operations require DGCA approval and compliance with Drone Rules 2021.",
            "metadata": {"source": "DGCA Guidelines", "category": "Regulations", "type": "legal"}
        },
        {
            "text": "Drone pilot licenses in India are categorized as: Nano (up to 250g - no license), Micro (250g-2kg), Small (2kg-25kg), Medium (25kg-150kg), and Large (above 150kg). Each category has specific training and certification requirements.",
            "metadata": {"source": "Pilot Licensing Guide", "category": "Licensing", "type": "regulatory"}
        },
        {
            "text": "Indian drone no-fly zones include: within 5km of airports, near international borders, military installations, government buildings, and during VIP movements. Real-time no-fly zone information is available on the Digital Sky platform.",
            "metadata": {"source": "No-Fly Zone Guidelines", "category": "Regulations", "type": "safety"}
        }
    ]
    
    for entry in manual_knowledge:
        documents.append(entry["text"])
        metadatas.append(entry["metadata"])
        ids.append(f"doc_{doc_id}")
        doc_id += 1
    
    if documents:
        embeddings = None
        if use_openai:
            print("🔄 Attempting to use OpenAI embeddings...")
            embeddings = generate_embeddings(documents)
            if not embeddings:
                print("⚠️ OpenAI embeddings failed (quota issue). Falling back to local embeddings...")
        
        if embeddings:
            print(f"📥 Adding {len(documents)} documents with OpenAI embeddings...")
            success = vector_db.add_documents(documents, metadatas, ids, embeddings)
        else:
            print(f"✅ Using FREE local embeddings (sentence-transformers)...")
            print(f"📥 Processing {len(documents)} documents (this may take 1-2 minutes)...")
            import sys
            sys.stdout.flush()  # Force output to show immediately
            success = vector_db.add_documents(documents, metadatas, ids)
            sys.stdout.flush()
        
        if success:
            print(f"\n🎉 Successfully ingested {len(documents)} document chunks into vector database!")
            stats = vector_db.get_collection_stats()
            print(f"📊 Total documents in database: {stats['total_documents']}")
        else:
            print("\n❌ Failed to ingest documents")
    else:
        print("\n⚠️ No documents found to ingest")

if __name__ == "__main__":
    print("🚀 Starting drone knowledge base ingestion...")
    ingest_drone_knowledge()
    print("\n✅ Ingestion complete!")
