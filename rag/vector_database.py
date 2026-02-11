import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions
import os
import sys
from typing import List, Dict, Any
import json

class VectorDatabaseService:
    """Service for managing vector database operations using ChromaDB"""
    
    def __init__(self, persist_directory: str = "./data/chromadb", use_local_embeddings: bool = True):
        self.persist_directory = persist_directory
        os.makedirs(persist_directory, exist_ok=True)
        
        print("🔄 Initializing ChromaDB...")
        import sys
        sys.stdout.flush()
        
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        print("🔄 Creating collection...")
        sys.stdout.flush()
        
        print("🔄 Getting collection...")
        sys.stdout.flush()
        
        self.collection = self.client.get_or_create_collection(
            name="drone_intelligence",
            metadata={"description": "Drone knowledge base with regulations, use cases, and technical data"}
        )
        
        print("✅ Collection obtained")
        sys.stdout.flush()
        
        self.use_local_embeddings = use_local_embeddings
        self.embedding_function = None
        
        if use_local_embeddings:
            print("🔄 Loading sentence-transformers model for embeddings...")
            sys.stdout.flush()
            try:
                self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                    model_name="all-MiniLM-L6-v2"
                )
                print("✅ Embedding model loaded successfully!")
            except Exception as e:
                print(f"⚠️ Could not load embedding model: {e}")
                print("   Will use ChromaDB's default embedding function")
            sys.stdout.flush()
        
        print(f"✅ Vector Database initialization complete!")
        sys.stdout.flush()
    
    def add_documents(self, documents: List[str], metadatas: List[Dict[str, Any]], ids: List[str], embeddings: List[List[float]] = None):
        """Add documents to the vector database with optional embeddings"""
        try:
            if embeddings:
                self.collection.add(
                    documents=documents,
                    metadatas=metadatas,
                    ids=ids,
                    embeddings=embeddings
                )
            else:
                if self.use_local_embeddings and not self.embedding_function:
                    print("🔄 Loading sentence-transformers model for embeddings...")
                    import sys
                    sys.stdout.flush()
                    self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                        model_name="all-MiniLM-L6-v2"
                    )
                    print("✅ Embedding model loaded!")
                    sys.stdout.flush()
                
                if self.embedding_function:
                    print(f"🔄 Generating embeddings for {len(documents)} documents...")
                    import sys
                    sys.stdout.flush()
                    
                    batch_size = 10
                    all_embeddings = []
                    
                    for i in range(0, len(documents), batch_size):
                        batch = documents[i:i+batch_size]
                        print(f"   Processing batch {i//batch_size + 1}/{(len(documents)-1)//batch_size + 1}...")
                        sys.stdout.flush()
                        batch_embeddings = self.embedding_function(batch)
                        all_embeddings.extend(batch_embeddings)
                    
                    print("✅ All embeddings generated!")
                    sys.stdout.flush()
                    
                    print(f"📥 Adding {len(documents)} documents to ChromaDB in batches...")
                    sys.stdout.flush()
                    
                    insert_batch_size = 10
                    for i in range(0, len(documents), insert_batch_size):
                        batch_docs = documents[i:i+insert_batch_size]
                        batch_metas = metadatas[i:i+insert_batch_size]
                        batch_ids = ids[i:i+insert_batch_size]
                        batch_embs = all_embeddings[i:i+insert_batch_size]
                        
                        print(f"   Inserting batch {i//insert_batch_size + 1}/{(len(documents)-1)//insert_batch_size + 1}...")
                        sys.stdout.flush()
                        
                        try:
                            self.collection.add(
                                documents=batch_docs,
                                metadatas=batch_metas,
                                ids=batch_ids,
                                embeddings=batch_embs
                            )
                            print(f"   ✅ Batch {i//insert_batch_size + 1} added!")
                            sys.stdout.flush()
                        except Exception as e:
                            print(f"   ❌ Error adding batch {i//insert_batch_size + 1}: {e}")
                            sys.stdout.flush()
                            import traceback
                            traceback.print_exc()
                            raise
                    
                    print("✅ All documents added to collection!")
                    sys.stdout.flush()
                else:
                    raise ValueError("No embeddings provided and no embedding function available")
            
            print(f"✅ Added {len(documents)} documents to vector database")
            return True
        except Exception as e:
            print(f"❌ Error adding documents: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def query(self, query_text: str = None, query_embedding: List[float] = None, n_results: int = 5) -> Dict[str, Any]:
        """Query the vector database with text or embedding"""
        try:
            print(f"🔍 Querying for: '{query_text[:50] if query_text else 'embedding'}'...")
            sys.stdout.flush()
            
            import threading
            import queue
            
            result_queue = queue.Queue()
            
            def run_query():
                try:
                    if self.embedding_function and query_text:
                        print("   Using local embedding function...")
                        sys.stdout.flush()
                        results = self.collection.query(
                            query_texts=[query_text],
                            n_results=n_results
                        )
                    elif query_embedding:
                        print("   Using provided embedding...")
                        sys.stdout.flush()
                        results = self.collection.query(
                            query_embeddings=[query_embedding],
                            n_results=n_results
                        )
                    elif query_text:
                        print("   Using fallback text query...")
                        sys.stdout.flush()
                        results = self.collection.query(
                            query_texts=[query_text],
                            n_results=n_results
                        )
                    else:
                        raise ValueError("Either query_text or query_embedding must be provided")
                    result_queue.put(("success", results))
                except Exception as e:
                    result_queue.put(("error", str(e)))
            
            query_thread = threading.Thread(target=run_query, daemon=True)
            query_thread.start()
            
            try:
                status, result = result_queue.get(timeout=30)  # 30 second timeout
                if status == "success":
                    print(f"✅ Query completed! Found {len(result.get('documents', [[]])[0])} results")
                    sys.stdout.flush()
                    return result
                else:
                    print(f"❌ Query error: {result}")
                    sys.stdout.flush()
                    return {"documents": [[]], "metadatas": [[]], "distances": [[]]}
            except queue.Empty:
                print("⚠️ Query timed out after 30 seconds")
                sys.stdout.flush()
                return {"documents": [[]], "metadatas": [[]], "distances": [[]]}
                
        except Exception as e:
            print(f"❌ Error querying database: {e}")
            import traceback
            traceback.print_exc()
            sys.stdout.flush()
            return {"documents": [[]], "metadatas": [[]], "distances": [[]]}
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """Get statistics about the collection"""
        try:
            count = self.collection.count()
            return {
                "total_documents": count,
                "name": self.collection.name,
                "metadata": self.collection.metadata
            }
        except Exception as e:
            print(f"⚠️ Could not get document count: {e}")
            return {
                "total_documents": 0,
                "name": self.collection.name,
                "metadata": self.collection.metadata
            }
    
    def clear_collection(self):
        """Clear all documents from the collection"""
        try:
            self.client.delete_collection(name="drone_intelligence")
            self.collection = self.client.create_collection(
                name="drone_intelligence",
                metadata={"description": "Drone knowledge base"}
            )
            print("✅ Collection cleared successfully")
        except Exception as e:
            print(f"❌ Error clearing collection: {e}")

vector_db = None

def get_vector_db() -> VectorDatabaseService:
    """Get or create vector database instance"""
    global vector_db
    if vector_db is None:
        vector_db = VectorDatabaseService()
    return vector_db
