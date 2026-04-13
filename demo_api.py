"""
Demo script to test the backend API with example meeting data
"""

import requests
import json
from io import BytesIO

API_URL = "http://localhost:8000"

print("=" * 60)
print("🧠 Backend API Demo - Processing Example Meeting")
print("=" * 60)

# Create a dummy video file for testing
print("\n[1] Creating mock video file...")
dummy_video = BytesIO(b"FAKE_VIDEO_DATA_FOR_TESTING")
dummy_video.name = "demo_meeting.mp4"

# Upload to backend
print("[2] Uploading mock meeting to backend...")
try:
    files = {"file": ("demo_meeting.mp4", dummy_video, "video/mp4")}
    response = requests.post(f"{API_URL}/upload-meeting/", files=files)
    
    if response.status_code == 200:
        result = response.json()
        print("\n✅ Meeting processed successfully!")
        print("\n" + "=" * 60)
        print("📊 MEETING ANALYSIS RESULTS")
        print("=" * 60)
        
        print(f"\n📌 Meeting ID: {result['id']}")
        print(f"📁 Filename: {result['filename']}")
        print(f"📅 Processed: {result['created_at']}")
        
        print("\n📝 SUMMARY:")
        print(f"{result['summary'][:150]}...")
        
        print("\n✅ KEY DECISIONS:")
        for i, decision in enumerate(result.get('decisions', []), 1):
            print(f"   {i}. {decision[:70]}...")
        
        print("\n📋 ACTION ITEMS:")
        actions = result.get('actions', [])
        if actions:
            for i, action in enumerate(actions, 1):
                print(f"   {i}. {action[:70]}...")
        else:
            print("   No action items detected")
        
        print("\n⚔️  DETECTED CONFLICTS:")
        conflicts = result.get('conflicts', [])
        if conflicts:
            for conflict in conflicts:
                print(f"   Type: {conflict['type']}")
                print(f"   Context: {conflict['context'][:80]}...")
                print()
        else:
            print("   ✓ No conflicts detected")
        
        print("=" * 60)
        
        # Test retrieving all meetings
        print("\n[3] Retrieving all meetings from database...")
        meetings_response = requests.get(f"{API_URL}/meetings/")
        if meetings_response.status_code == 200:
            meetings = meetings_response.json()
            print(f"✅ Total meetings in database: {len(meetings)}")
            
            if meetings:
                print(f"\nLatest meeting summary:")
                latest = meetings[-1]
                print(f"  - ID: {latest['id']}")
                print(f"  - File: {latest['filename']}")
                print(f"  - Date: {latest['created_at']}")
        
        # Test search functionality
        print("\n[4] Testing search functionality...")
        search_response = requests.get(f"{API_URL}/search/", params={"query": "react"})
        if search_response.status_code == 200:
            search_results = search_response.json()
            print(f"✅ Found {len(search_results)} results for 'react'")
        
        # Test getting all decisions
        print("\n[5] Retrieving all decisions...")
        decisions_response = requests.get(f"{API_URL}/decisions/")
        if decisions_response.status_code == 200:
            decisions = decisions_response.json()
            print(f"✅ Total decisions stored: {len(decisions)}")
        
        # Test getting all conflicts
        print("\n[6] Retrieving all conflicts...")
        conflicts_response = requests.get(f"{API_URL}/conflicts/")
        if conflicts_response.status_code == 200:
            conflicts = conflicts_response.json()
            print(f"✅ Total conflicts detected: {len(conflicts)}")
        
        print("\n" + "=" * 60)
        print("🚀 DEMO COMPLETE!")
        print("=" * 60)
        print("\n📊 API Endpoints Available:")
        print("  POST   /upload-meeting/      → Upload & analyze meeting")
        print("  GET    /meetings/            → Get all meetings")
        print("  GET    /meetings/{id}        → Get specific meeting")
        print("  GET    /decisions/           → Get all decisions")
        print("  GET    /actions/             → Get all action items")
        print("  GET    /conflicts/           → Get all conflicts")
        print("  GET    /search/?query=...    → Search by keyword")
        print("  GET    /health              → Health check")
        print("\n🎨 Start Streamlit frontend:")
        print("  streamlit run streamlit_app.py")
        print("\n" + "=" * 60)
    
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ Error: {str(e)}")
    print("\n💡 Make sure the backend is running:")
    print("   python -m uvicorn main:app --reload --port 8000")
