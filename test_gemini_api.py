import requests
import json

# Test the API with a simple question
def test_api():
    api_url = "http://127.0.0.1:8081/generate-answer"
    
    test_data = {
        "messages": [
            {
                "role": "user", 
                "content": "How do I initialize a new Git repository?"
            }
        ]
    }
    
    try:
        print("🧪 Testing API with Gemini LLM...")
        response = requests.post(api_url, json=test_data)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ API Response received!")
            print(f"Number of messages: {len(result['messages'])}")
            print(f"Last message (AI response): {result['messages'][-1]['content'][:200]}...")
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    test_api()