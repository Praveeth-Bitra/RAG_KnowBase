"""
Test CV Search System with sample CV data
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from cv_search_system import CVSearchSystem
    print("✅ CV Search System imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "langchain-google-genai", "pypdf2"])
    try:
        from cv_search_system import CVSearchSystem
        print("✅ CV Search System imported successfully after installation")
    except ImportError as e2:
        print(f"❌ Still failed to import: {e2}")
        sys.exit(1)

def test_cv_system_with_text():
    """Test CV system using text file instead of PDF."""
    
    print("🎯 Testing CV Search System")
    print("=" * 50)
    
    # Initialize CV system
    cv_system = CVSearchSystem()
    cv_system.initialize_components()
    
    # Read CV text file
    cv_text_path = "data/raw/Thanush_Chowdary_CV.txt"
    
    if not os.path.exists(cv_text_path):
        print(f"❌ CV text file not found: {cv_text_path}")
        return
    
    print(f"📄 Reading CV from: {cv_text_path}")
    
    # Read text content
    with open(cv_text_path, 'r', encoding='utf-8') as f:
        cv_text = f.read()
    
    print(f"📝 Loaded {len(cv_text)} characters")
    
    # Process text manually (simulate PDF processing)
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain.schema import Document
    from langchain_community.vectorstores import Chroma
    import shutil
    
    # Create text chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    chunks = text_splitter.split_text(cv_text)
    print(f"🧩 Created {len(chunks)} text chunks")
    
    # Create documents with metadata
    documents = []
    for i, chunk in enumerate(chunks):
        doc = Document(
            page_content=chunk,
            metadata={
                "source": "Thanush_Chowdary_CV.txt",
                "chunk_id": i,
                "document_type": "cv",
                "total_chunks": len(chunks)
            }
        )
        documents.append(doc)
    
    # Remove existing CV vectorstore if it exists
    cv_vectorstore_path = "data/cv_vectorstore"
    if os.path.exists(cv_vectorstore_path):
        shutil.rmtree(cv_vectorstore_path)
        print("🗑️ Removed existing CV vector store")
    
    # Create new vectorstore for CV
    print("🔧 Creating CV vector store...")
    cv_system.vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=cv_system.embeddings,
        persist_directory=cv_vectorstore_path
    )
    
    print("✅ CV vector store created successfully")
    
    # Test search queries
    test_queries = [
        "What programming languages does Thanush know?",
        "What is his educational background?",
        "What work experience does he have?",
        "What projects has he worked on?",
        "What certifications does he have?",
        "What are his technical skills?"
    ]
    
    print("\n🔍 Testing search queries:")
    print("-" * 50)
    
    for query in test_queries:
        print(f"\n❓ Query: {query}")
        result = cv_system.search_cv(query)
        
        if result['answer']:
            print(f"✅ Answer: {result['answer'][:200]}...")
        else:
            print("❌ No answer generated")
    
    print("\n🎯 CV Search System Test Completed!")

if __name__ == "__main__":
    test_cv_system_with_text()