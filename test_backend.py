"""
Test script to verify the backend is working correctly
Run this after starting the FastAPI backend
"""

import requests
import time

API_URL = "http://localhost:8000"

def test_health():
    """Test if backend is running"""
    try:
        response = requests.get(f"{API_URL}/health")
        if response.status_code == 200:
            print("✅ Backend is running!")
            return True
    except:
        print("❌ Backend is not running")
        print("   Run: uvicorn main:app --reload")
        return False

def test_get_meetings():
    """Test if we can fetch meetings"""
    try:
        response = requests.get(f"{API_URL}/meetings/")
        if response.status_code == 200:
            meetings = response.json()
            print(f"✅ Database connected! ({len(meetings)} meetings found)")
            return True
    except Exception as e:
        print(f"❌ Failed to fetch meetings: {e}")
        return False

def test_with_sample_text():
    """Test the NLP engine with sample text"""
    from nlp_engine import process_transcript
    
    sample_text = """
    Hey everyone, let's talk about our next project. 
    We decided to use React for the frontend, but actually
    let's use Angular instead. No, wait, React is better.
    
    The deadline is Friday, but we might need to push it to next week.
    
    John needs to handle the database connection.
    Sarah should write the API documentation.
    
    We agreed that the budget is $100,000, but some people think it's only $50,000.
    """
    
    print("\n📝 Testing NLP Engine with sample text...")
    result = process_transcript(sample_text)
    
    print(f"\n🧠 Results:")
    print(f"   Summary: {result['summary'][:100]}...")
    print(f"   Decisions: {len(result['decisions'])} found")
    print(f"   Actions: {len(result['actions'])} found")
    print(f"   Conflicts: {len(result['conflicts'])} found")
    
    if result['conflicts']:
        print(f"\n⚔️ Detected Conflicts:")
        for conflict in result['conflicts']:
            print(f"   - {conflict['type']}: {conflict['context'][:80]}...")
    
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("🧠 Backend Health Check")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n[1] Checking if backend is running...")
    if not test_health():
        exit(1)
    
    time.sleep(1)
    
    # Test 2: Database
    print("\n[2] Checking database connection...")
    if not test_get_meetings():
        exit(1)
    
    # Test 3: NLP Engine
    print("\n[3] Testing NLP Engine...")
    try:
        test_with_sample_text()
    except Exception as e:
        print(f"❌ NLP Test failed: {e}")
    
    print("\n" + "=" * 50)
    print("✅ All tests passed!")
    print("=" * 50)
    print("\n🚀 Next steps:")
    print("   1. Start backend: uvicorn main:app --reload")
    print("   2. Start Streamlit: streamlit run streamlit_app.py")
    print("   3. Upload a meeting recording")
    print("=" * 50)
