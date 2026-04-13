# 🧠 Google Meet Decision Engine - Setup & Run Guide

## 📋 Project Structure

```
google meet decision/
├── main.py                 # FastAPI backend
├── database.py            # Database configuration
├── models.py              # SQLAlchemy models
├── audio_processor.py     # Audio extraction & transcription
├── nlp_engine.py          # Decision & conflict detection
├── streamlit_app.py       # Streamlit frontend
├── requirements.txt       # Python dependencies
├── meetings.db            # SQLite database (auto-created)
└── uploads/              # Temp folder for uploaded files (auto-created)
```

## 🚀 Quick Start

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** First run of Whisper will download the model (~140MB). Be patient!

### 2️⃣ Run the Backend (Terminal 1)

```bash
uvicorn main:app --reload
```

✅ Backend will be available at: `http://localhost:8000`

**Check API docs:** `http://localhost:8000/docs`

### 3️⃣ Run Streamlit Frontend (Terminal 2)

```bash
streamlit run streamlit_app.py
```

✅ Streamlit will open at: `http://localhost:8501`

---

## 📊 Features

### ✅ Backend Features
- **Upload & Process Meetings** - MP4, MOV, MKV support
- **Audio Extraction** - From video files
- **Speech-to-Text** - Using OpenAI Whisper
- **Decision Extraction** - Identifies key decisions
- **Action Item Extraction** - Extracts TODO items
- **⚔️ Conflict Detection** - Finds contradictions & disagreements
- **Memory Storage** - SQLite database
- **Search API** - Query across all meetings
- **REST API** - Full API documentation

### 🎨 Frontend Features
- **📥 Upload Meetings** - Drag & drop interface
- **📊 Dashboard** - View all processed meetings
- **⚔️ Conflicts Panel** - Review all detected conflicts
- **✅ Decisions Panel** - Browse all decisions
- **📋 Actions Panel** - Action items tracker
- **🔍 Search** - Full-text search across meetings

---

## 🔧 API Endpoints

### Upload & Process
```bash
POST /upload-meeting/
# Upload a video file, returns: summary, decisions, actions, conflicts
```

### Retrieve Data
```bash
GET /meetings/              # All meetings
GET /meetings/{id}          # Specific meeting
GET /decisions/             # All decisions
GET /actions/               # All action items
GET /conflicts/             # All conflicts
GET /search/?query=keyword  # Search by keyword
```

### Example Using cURL
```bash
# Upload a meeting
curl -X POST "http://localhost:8000/upload-meeting/" \
  -F "file=@meeting.mp4"

# Get all meetings
curl "http://localhost:8000/meetings/"

# Search
curl "http://localhost:8000/search/?query=deadline"
```

---

## 🤖 How It Works

### Upload Flow
```
User uploads MP4 → Backend saves file
                → Extract audio (moviepy)
                → Transcribe (Whisper)
                → Process text (NLP)
                   ├── Extract summary
                   ├── Find decisions
                   ├── Extract actions
                   └── Detect conflicts ⚔️
                → Store in database
                → Return results to Streamlit
                → Clean up temp files
```

### Conflict Detection
Identifies contradictions like:
- ✗ "Use React" vs "Use Angular"
- ✗ "Deadline Friday" vs "Deadline Next Week"
- ✗ "Budget $100K" vs "Budget $50K"

---

## 📁 Database

**Location:** `meetings.db` (auto-created)

**Tables:**
- `meetings` - Stores transcripts, summaries, decisions, actions, conflicts

**To reset database:**
```bash
rm meetings.db
# Database will be recreated on next run
```

---

## 🧪 Testing

### Test with Sample Video
1. Use any MP4/MOV file with dialogue
2. Upload via Streamlit UI
3. Wait for processing (depends on file size)
4. View results in real-time

### Test API Directly
```bash
# Health check
curl http://localhost:8000/health

# Get all meetings (should be empty initially)
curl http://localhost:8000/meetings/
```

---

## 🐛 Troubleshooting

### Issue: "Connection Error" in Streamlit
**Solution:** Make sure backend is running
```bash
uvicorn main:app --reload
```

### Issue: Whisper download stuck
**Solution:** First run downloads ~140MB model. Be patient (2-5 minutes)

### Issue: "No module named 'moviepy'"
**Solution:** Reinstall dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Port 8000 already in use
**Solution:** Use different port
```bash
uvicorn main:app --reload --port 8001
```

Then update `streamlit_app.py` line 10:
```python
API_URL = "http://localhost:8001"
```

---

## 🚀 Production Ready Upgrades

1. **PostgreSQL** - Replace SQLite
   ```python
   DATABASE_URL = "postgresql://user:pass@localhost/db"
   ```

2. **LLM-Based Insights** - Use GPT for better extraction
   ```python
   from openai import OpenAI
   # Add LLM calls in nlp_engine.py
   ```

3. **Vector Database** - Add semantic search
   ```bash
   pip install faiss-cpu
   # Add vector DB integration
   ```

4. **Google Drive Integration** - Auto-fetch recordings
   ```bash
   pip install google-auth-oauthlib google-api-python-client
   ```

5. **Slack Integration** - Post summaries to Slack

---

## 📞 Support

For issues or questions:
1. Check logs in Streamlit and Terminal
2. Verify API is running (http://localhost:8000/health)
3. Check file permissions

---

**Happy Meeting Intelligence! 🧠**
