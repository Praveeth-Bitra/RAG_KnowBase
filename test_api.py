import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    print("Testing imports...")
    from ragchallenge.api.interfaces.database import DocumentStore
    print("✓ DocumentStore imported successfully")
    
    from ragchallenge.api.config import Settings
    print("✓ Settings imported successfully")
    
    settings = Settings()
    print(f"✓ Settings loaded: {settings.app_name}")
    
    # Test database initialization
    print("Testing database initialization...")
    db = DocumentStore(
        model_name=settings.embedding_model,
        device=settings.embedding_model_device,
        persist_directory=settings.data_dir
    )
    print("✓ Database initialized successfully")
    
    print("All tests passed! The API should work now.")
    
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()