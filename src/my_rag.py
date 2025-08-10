import chromadb
import os
from typing import List, Dict, Any
from pathlib import Path

# Optional import for PDF processing
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("Warning: PyPDF2 not available. PDF processing will be disabled.")

# Initialize ChromaDB client (relative to project root)
import os
project_root = os.path.dirname(os.path.dirname(__file__))
chroma_path = os.path.join(project_root, "data", "chroma_db")
client = chromadb.PersistentClient(path=chroma_path)

# Create or get collection
collection = client.get_or_create_collection("papers")

def add_paper(text: str, source: str, metadata: Dict[str, Any] = None):
    """Add a paper or document chunk to the vector store."""
    if metadata is None:
        metadata = {}
    
    # Add source to metadata
    metadata["source"] = source
    
    # Generate a simple ID (you might want to use a proper UUID in production)
    doc_id = f"doc_{hash(text) % 1000000}"
    
    collection.add(
        documents=[text],
        metadatas=[metadata],
        ids=[doc_id]
    )
    print(f"Added document with ID: {doc_id}")

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from a PDF file."""
    if not PDF_AVAILABLE:
        print("Error: PyPDF2 not available for PDF processing")
        return ""
    
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text() + "\n"
            
            return text.strip()
    except Exception as e:
        print(f"Error extracting text from PDF {pdf_path}: {e}")
        return ""

def load_papers_from_directory(directory_path: str, recursive: bool = False):
    """Load all text and PDF files from a directory into the vector store.
    
    Args:
        directory_path: Path to the directory containing files
        recursive: If True, search subdirectories recursively
    """
    path = Path(directory_path)
    if not path.exists():
        print(f"Directory {directory_path} does not exist")
        return
    
    if not path.is_dir():
        print(f"Path {directory_path} is not a directory")
        return
    
    # Define search patterns
    patterns = ["*.txt", "*.pdf", "*.PDF", "*.TXT"]  # Include uppercase extensions
    files_processed = 0
    files_failed = 0
    
    print(f"Scanning directory: {directory_path}")
    if recursive:
        print("  (including subdirectories)")
    
    for pattern in patterns:
        # Use rglob for recursive search, glob for non-recursive
        search_method = path.rglob if recursive else path.glob
        
        for file_path in search_method(pattern):
            try:
                file_ext = file_path.suffix.lower()
                relative_path = file_path.relative_to(path)
                
                print(f"Processing {file_ext.upper()}: {relative_path}")
                
                if file_ext == '.pdf':
                    content = extract_text_from_pdf(str(file_path))
                elif file_ext == '.txt':
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                else:
                    continue
                
                if content and content.strip():
                    add_paper(content, str(file_path))
                    files_processed += 1
                    print(f"  ✅ Added {len(content)} characters")
                else:
                    print(f"  ⚠️  Warning: No content extracted")
                    files_failed += 1
                    
            except Exception as e:
                print(f"  ❌ Error processing {file_path.name}: {e}")
                files_failed += 1
    
    print(f"\n📊 Summary:")
    print(f"  ✅ Successfully processed: {files_processed} files")
    if files_failed > 0:
        print(f"  ❌ Failed to process: {files_failed} files")
    
    if files_processed == 0:
        print(f"  No supported files found in {directory_path}")
        print(f"  Supported formats: PDF, TXT")

def retrieve_topk(query: str, k: int = 5) -> List[Dict[str, str]]:
    """Retrieve top-k most relevant documents for a query."""
    try:
        # Query the collection
        results = collection.query(
            query_texts=[query],
            n_results=k
        )
        
        # Format results
        formatted_results = []
        if results['documents'] and len(results['documents']) > 0:
            documents = results['documents'][0]  # First query results
            metadatas = results['metadatas'][0] if results['metadatas'] else [{}] * len(documents)
            
            for doc, meta in zip(documents, metadatas):
                formatted_results.append({
                    "text": doc,
                    "source": meta.get("source", "unknown")
                })
        
        return formatted_results
    
    except Exception as e:
        print(f"Error during retrieval: {e}")
        return []

def clear_collection():
    """Clear all documents from the collection."""
    try:
        # Get all IDs and delete them
        all_data = collection.get()
        if all_data['ids']:
            collection.delete(ids=all_data['ids'])
        print("Collection cleared")
    except Exception as e:
        print(f"Error clearing collection: {e}")

def get_collection_info():
    """Get information about the current collection."""
    try:
        count = collection.count()
        print(f"Collection contains {count} documents")
        return count
    except Exception as e:
        print(f"Error getting collection info: {e}")
        return 0

# Example usage
if __name__ == "__main__":
    # Example: Add some sample documents
    sample_docs = [
        {
            "text": "Machine learning is a subset of artificial intelligence that focuses on algorithms that can learn from data.",
            "source": "intro_to_ml.txt"
        },
        {
            "text": "Neural networks are computing systems inspired by biological neural networks that constitute animal brains.",
            "source": "neural_networks.txt"
        },
        {
            "text": "Deep learning is part of a broader family of machine learning methods based on artificial neural networks.",
            "source": "deep_learning.txt"
        }
    ]
    
    # Clear existing data (optional)
    # clear_collection()
    
    # Add sample documents
    for doc in sample_docs:
        add_paper(doc["text"], doc["source"])
    
    # Test retrieval
    query = "What is machine learning?"
    results = retrieve_topk(query, k=2)
    
    print(f"\nQuery: {query}")
    print("Results:")
    for i, result in enumerate(results, 1):
        print(f"{i}. Source: {result['source']}")
        print(f"   Text: {result['text'][:100]}...")
        print()
