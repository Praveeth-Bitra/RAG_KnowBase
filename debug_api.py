import sys
import os
import traceback
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    print("Testing API components...")
    
    # Test 1: Database initialization
    print("1. Testing database initialization...")
    from ragchallenge.api.database import DATABASE
    print(f"✅ Database initialized successfully: {type(DATABASE)}")
    
    # Test 2: LLM initialization
    print("2. Testing LLM initialization...")
    from ragchallenge.api.llm import LLM
    print(f"✅ LLM initialized successfully: {type(LLM)}")
    
    # Test 3: RAG model initialization
    print("3. Testing RAG model initialization...")
    from ragchallenge.api.rag import RAG_MODEL
    print(f"✅ RAG model initialized successfully: {type(RAG_MODEL)}")
    
    # Test 4: Test a simple query
    print("4. Testing simple query...")
    result = RAG_MODEL.answer_question("What is Git?")
    print(f"✅ Query result: {result}")
    
    print("\n🎉 All components working!")
    
except Exception as e:
    print(f"❌ Error occurred: {e}")
    print("Full traceback:")
    traceback.print_exc()