"""
Test Generic RAG System - Complete Flow Demo
This script demonstrates the end-to-end functionality of the RAG system.
"""

import requests
import json
import time
from pathlib import Path

# Configuration
API_URL = "http://localhost:8082"
TEST_USER_ID = f"test-user-{int(time.time())}"

def print_section(title):
    """Print formatted section header."""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60 + "\n")

def test_upload_document():
    """Test document upload functionality."""
    print_section("TEST 1: Upload Document")
    
    # Check if test document exists
    test_doc = Path("data/raw/conda-tutorial.md")
    
    if not test_doc.exists():
        print(f"❌ Test document not found: {test_doc}")
        print("Creating a sample document for testing...")
        
        # Create a sample document
        sample_content = """
# Sample Document for RAG Testing

## Introduction
This is a sample document to demonstrate the RAG system's capabilities.
The system can process any type of document and answer questions about its content.

## Features
- Document upload (PDF, DOCX, TXT, MD)
- Automatic text chunking
- Vector embeddings
- Semantic search
- AI-powered answers using Google Gemini

## Use Cases
1. Research paper analysis
2. Technical documentation Q&A
3. Legal document review
4. Educational content exploration
5. Knowledge base creation

## Conclusion
This RAG system is completely generic and works with any document type!
        """
        
        test_doc = Path("test_sample_doc.txt")
        test_doc.write_text(sample_content)
        print(f"✅ Created sample document: {test_doc}")
    
    try:
        print(f"📤 Uploading document: {test_doc.name}")
        
        with open(test_doc, 'rb') as f:
            files = {'file': f}
            params = {'user_id': TEST_USER_ID}
            response = requests.post(f"{API_URL}/documents/upload", files=files, params=params)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Upload successful!")
            print(f"   Document: {result['document_name']}")
            print(f"   Chunks: {result['chunks_created']}")
            print(f"   User ID: {result['user_id']}")
            print(f"   Preview: {result.get('text_preview', '')[:100]}...")
            return True
        else:
            print(f"❌ Upload failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_list_documents():
    """Test listing uploaded documents."""
    print_section("TEST 2: List Documents")
    
    try:
        print(f"📋 Fetching documents for user: {TEST_USER_ID}")
        
        response = requests.get(f"{API_URL}/documents/list/{TEST_USER_ID}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Found {result['total_documents']} document(s)")
            
            for doc in result['documents']:
                print(f"   📄 {doc['name']}")
                print(f"      Chunks: {doc['chunks']}")
                print(f"      Type: {doc['document_type']}")
            return True
        else:
            print(f"❌ Failed to list documents: {response.status_code}")
            return False
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_ask_question(question):
    """Test asking a question."""
    print_section(f"TEST 3: Ask Question")
    
    try:
        print(f"❓ Question: {question}")
        print(f"🤖 Processing with RAG + Gemini...")
        
        payload = {
            "messages": [
                {"role": "user", "content": question}
            ]
        }
        
        params = {'user_id': TEST_USER_ID}
        
        response = requests.post(
            f"{API_URL}/generate-answer",
            json=payload,
            params=params
        )
        
        if response.status_code == 200:
            result = response.json()
            
            # Extract answer
            answer = ""
            for msg in result.get("messages", []):
                if msg.get("role") == "system":
                    answer = msg.get("content", "")
            
            print(f"\n✅ Answer received!")
            print(f"\n{'='*60}")
            print(answer)
            print(f"{'='*60}\n")
            
            # Show expanded queries
            if result.get("questions"):
                print(f"🔍 Query Expansion (used these variations):")
                for i, q in enumerate(result["questions"], 1):
                    print(f"   {i}. {q}")
            
            # Show retrieved chunks
            if result.get("documents"):
                print(f"\n📚 Retrieved {len(result['documents'])} relevant chunk(s)")
                print(f"   (First chunk preview):")
                print(f"   {result['documents'][0][:200]}...")
            
            print(f"\n💡 Knowledge Base: {result.get('knowledge_base_type', 'unknown')}")
            
            return True
        else:
            print(f"❌ Failed to get answer: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_vectorstore_info():
    """Test getting vectorstore information."""
    print_section("TEST 4: Vectorstore Info")
    
    try:
        print(f"📊 Fetching vectorstore info...")
        
        response = requests.get(f"{API_URL}/documents/vectorstore/info/{TEST_USER_ID}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Vectorstore Info:")
            print(f"   User ID: {result['user_id']}")
            print(f"   Total Documents: {result['total_documents']}")
            print(f"   Total Chunks: {result['total_chunks']}")
            print(f"   Status: {result['status']}")
            return True
        else:
            print(f"❌ Failed to get info: {response.status_code}")
            return False
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_cleanup():
    """Clean up test data."""
    print_section("TEST 5: Cleanup")
    
    try:
        print(f"🧹 Clearing test vectorstore...")
        
        response = requests.post(f"{API_URL}/documents/clear/{TEST_USER_ID}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ {result['message']}")
            return True
        else:
            print(f"❌ Failed to clear: {response.status_code}")
            return False
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def main():
    """Run all tests."""
    print("\n" + "🚀"*30)
    print("    RAG SYSTEM - COMPLETE FLOW TEST")
    print("🚀"*30)
    
    print(f"\n🔧 Test Configuration:")
    print(f"   API URL: {API_URL}")
    print(f"   Test User ID: {TEST_USER_ID}")
    
    # Check API availability
    try:
        response = requests.get(f"{API_URL}/docs")
        if response.status_code != 200:
            print("\n❌ API is not accessible!")
            print("   Please ensure the backend is running: python main.py")
            return
    except:
        print("\n❌ Cannot connect to API!")
        print("   Please ensure the backend is running: python main.py")
        return
    
    print("\n✅ API is accessible!\n")
    
    # Run tests
    tests_passed = 0
    tests_total = 5
    
    # Test 1: Upload
    if test_upload_document():
        tests_passed += 1
        time.sleep(1)  # Give system time to process
    
    # Test 2: List
    if test_list_documents():
        tests_passed += 1
        time.sleep(1)
    
    # Test 3: Ask questions
    questions = [
        "What are the main features of this document?",
        "What are the use cases mentioned?",
        "What types of files can be uploaded?"
    ]
    
    for question in questions:
        if test_ask_question(question):
            tests_passed += 1
            time.sleep(2)  # Give time between questions
            break  # Just test one question for demo
        else:
            break
    
    # Test 4: Info
    if test_vectorstore_info():
        tests_passed += 1
        time.sleep(1)
    
    # Test 5: Cleanup
    if test_cleanup():
        tests_passed += 1
    
    # Summary
    print("\n" + "="*60)
    print(f"  TEST SUMMARY")
    print("="*60)
    print(f"\n✅ Tests Passed: {tests_passed}/{tests_total}")
    
    if tests_passed == tests_total:
        print("\n🎉 All tests passed! The RAG system is working correctly!")
        print("\n📝 User Flow Demonstrated:")
        print("   1. ✅ Upload PDF/DOCX/TXT/MD document")
        print("   2. ✅ Document chunked and embedded")
        print("   3. ✅ Chunks stored in vector database")
        print("   4. ✅ Asked question")
        print("   5. ✅ Retrieved relevant chunks (RAG)")
        print("   6. ✅ Generated answer with Gemini")
        print("   7. ✅ Returned response to user")
    else:
        print("\n⚠️  Some tests failed. Please check the output above.")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
