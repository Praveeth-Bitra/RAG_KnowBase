"""
CV Search System Demo
Demonstrate the complete CV search functionality
"""

import os
from pathlib import Path

def demo_cv_search():
    """Demonstrate CV search functionality."""
    
    print("🎯 CV Search System Demo")
    print("=" * 50)
    
    # Check if CV file exists
    cv_path = Path("data/raw/Thanush_Chowdary_CV.txt")
    
    if not cv_path.exists():
        print(f"❌ CV file not found at: {cv_path}")
        return
    
    # Read CV content
    with open(cv_path, 'r', encoding='utf-8') as f:
        cv_content = f.read()
    
    print(f"📄 Loaded CV: {cv_path}")
    print(f"📝 Content length: {len(cv_content)} characters")
    
    # Demo search function
    def search_cv(query):
        """Simple search function."""
        query_lower = query.lower()
        lines = cv_content.split('\n')
        
        relevant_lines = []
        query_words = query_lower.split()
        
        for line in lines:
            line_lower = line.lower()
            if any(word in line_lower for word in query_words):
                relevant_lines.append(line.strip())
        
        return relevant_lines
    
    # Demo queries
    demo_queries = [
        "programming languages",
        "education degree",
        "work experience",
        "projects applications", 
        "certifications aws",
        "skills technical"
    ]
    
    print("\n🔍 Demo Search Queries:")
    print("-" * 30)
    
    for query in demo_queries:
        print(f"\n❓ Query: '{query}'")
        results = search_cv(query)
        
        if results:
            print(f"✅ Found {len(results)} matches:")
            for i, result in enumerate(results[:3], 1):  # Show top 3
                if result:
                    print(f"  {i}. {result[:80]}...")
        else:
            print("❌ No matches found")
    
    print(f"\n🌐 GUI Access: http://localhost:7863")
    print("📱 Use the web interface for interactive search!")

if __name__ == "__main__":
    demo_cv_search()