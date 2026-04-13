import streamlit as st
import requests
import json
from datetime import datetime

# Configuration
API_URL = "http://localhost:8000"

# Helper function to safely parse string data
def safe_parse_json(data, default=[]):
    """Safely parse JSON string or return default value"""
    if isinstance(data, list):
        # Already a list, return as is
        return data
    if isinstance(data, dict):
        # Already a dict, return as is
        return data
    if isinstance(data, str):
        try:
            # Try to parse as JSON
            return json.loads(data)
        except (json.JSONDecodeError, ValueError):
            try:
                # Try to evaluate as Python literal (for legacy data)
                import ast
                return ast.literal_eval(data)
            except (ValueError, SyntaxError):
                # Return default if parsing fails
                return default
    return default

st.set_page_config(
    page_title="🧠 Meeting Intelligence Engine",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    /* Main title styling */
    .main-title {
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 40px;
        border-radius: 10px;
        margin-bottom: 30px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .main-title h1 {
        margin: 0;
        font-size: 2.5em;
        font-weight: 700;
    }
    
    .main-title p {
        margin: 10px 0 0 0;
        font-size: 1.1em;
        opacity: 0.95;
    }
    
    /* Card styling */
    .result-card {
        background: #f8f9fa;
        padding: 20px;
        border-radius: 8px;
        border-left: 5px solid #667eea;
        margin: 10px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    }
    
    /* Metrics styling */
    .metric-card {
        padding: 20px;
        border-radius: 8px;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    /* Section headers */
    .section-header {
        border-bottom: 3px solid #667eea;
        padding-bottom: 15px;
        margin-bottom: 25px;
    }
    
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 1.1em;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Header with gradient
st.markdown("""
<div class="main-title">
    <h1>🧠 Meeting Intelligence Engine</h1>
    <p>AI-Powered Decision Extraction & Conflict Detection</p>
</div>
""", unsafe_allow_html=True)

# Navigation using tabs for better UX
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📥 Upload Meeting",
    "📊 Dashboard", 
    "⚔️ Conflicts",
    "✅ Decisions",
    "📋 Actions"
])

menu = None  # Initialize menu variable

# ==============================
# 📥 Upload Meeting Section
# ==============================
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📤 Upload Your Meeting Recording")
        st.markdown("""
        **Supported Formats:** MP4 • MOV • MKV
        
        Our AI engine will extract:
        - 📝 Meeting summary and key points
        - ✅ Important decisions made
        - 📋 Action items and assignments
        - ⚔️ Potential conflicts or disagreements
        """)
    
    with col2:
        st.info("💡 Tip: Ensure clear audio quality for best results")
    
    st.divider()
    
    uploaded_file = st.file_uploader(
        "Choose a meeting recording file",
        type=["mp4", "mov", "mkv"],
        label_visibility="collapsed"
    )
    
    if uploaded_file is not None:
        col_left, col_right = st.columns([2, 1])
        with col_left:
            st.success(f"✅ File selected: **{uploaded_file.name}**")
            st.text(f"File size: {uploaded_file.size / (1024*1024):.2f} MB")
        
        with col_right:
            if st.button("🚀 Process Meeting", use_container_width=True, type="primary"):
                with st.spinner("⏳ Processing your meeting... (This may take a few minutes)"):
                    try:
                        # Upload file to backend
                        files = {"file": (uploaded_file.name, uploaded_file.getbuffer())}
                        response = requests.post(f"{API_URL}/upload-meeting/", files=files)
                        
                        if response.status_code == 200:
                            result = response.json()
                            
                            st.success("✅ Meeting processed successfully!")
                            st.balloons()
                            
                            st.divider()
                            
                            # Meeting Info Card
                            col_info1, col_info2, col_info3, col_info4 = st.columns(4)
                            with col_info1:
                                st.metric("🎤 Meeting ID", result['id'])
                            with col_info2:
                                st.metric("📁 File Name", result['filename'][:20] + "..." if len(result['filename']) > 20 else result['filename'])
                            with col_info3:
                                st.metric("⏰ Processed", result['created_at'].split()[0])
                            with col_info4:
                                st.metric("📊 Status", "Complete")
                            
                            st.divider()
                            
                            # Summary
                            st.markdown("### 📝 Meeting Summary")
                            with st.container():
                                st.markdown(f"""
                                <div class="result-card">
                                    {result["summary"]}
                                </div>
                                """, unsafe_allow_html=True)
                            
                            st.divider()
                            
                            # Results in columns
                            col_decisions, col_actions = st.columns(2)
                            
                            with col_decisions:
                                st.markdown("### ✅ Key Decisions")
                                decisions = result.get("decisions", [])
                                if decisions:
                                    for i, decision in enumerate(decisions, 1):
                                        st.markdown(f"""
                                        <div class="result-card">
                                            <strong>{i}. {decision}</strong>
                                        </div>
                                        """, unsafe_allow_html=True)
                                else:
                                    st.info("No decisions detected")
                            
                            with col_actions:
                                st.markdown("### 📋 Action Items")
                                actions = result.get("actions", [])
                                if actions:
                                    for i, action in enumerate(actions, 1):
                                        st.markdown(f"""
                                        <div class="result-card">
                                            <strong>{i}. {action}</strong>
                                        </div>
                                        """, unsafe_allow_html=True)
                                else:
                                    st.info("No action items detected")
                            
                            st.divider()
                            
                            # Conflicts
                            st.markdown("### ⚔️ Detected Conflicts")
                            conflicts = result.get("conflicts", [])
                            if conflicts:
                                for i, conflict in enumerate(conflicts, 1):
                                    with st.container():
                                        st.warning(f"""
                                        **Conflict #{i}**: {conflict.get('type', 'Conflict')}
                                        
                                        {conflict.get('context', 'No context')}
                                        """)
                            else:
                                st.success("✅ No conflicts detected!")
                        
                        else:
                            st.error(f"❌ Error: {response.text}")
                    
                    except Exception as e:
                        st.error(f"❌ Connection Error: {str(e)}")
                        st.info("💡 Make sure the backend is running: `uvicorn main:app --reload`")

# ==============================
# 📊 Dashboard Section
# ==============================
with tab2:
    st.markdown("### 📊 Meetings Analytics Dashboard")
    
    try:
        response = requests.get(f"{API_URL}/meetings/")
        
        if response.status_code == 200:
            meetings = response.json()
            
            if meetings:
                # Summary Stats with better styling
                st.markdown("#### 📈 Quick Stats")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric(
                        "📁 Total Meetings",
                        len(meetings),
                        delta="meetings processed"
                    )
                
                with col2:
                    total_decisions = sum(len(safe_parse_json(m.get("decisions", "[]"))) for m in meetings)
                    st.metric("✅ Decisions", total_decisions, delta="key decisions")
                
                with col3:
                    total_actions = sum(len(safe_parse_json(m.get("actions", "[]"))) for m in meetings)
                    st.metric("📋 Action Items", total_actions, delta="items assigned")
                
                with col4:
                    total_conflicts = sum(len(safe_parse_json(m.get("conflicts", "[]"))) for m in meetings)
                    st.metric("⚠️ Conflicts", total_conflicts, delta="conflicts found")
                
                st.divider()
                
                # Meeting Details with better cards
                st.markdown("#### 📚 Meeting Records")
                
                for meeting in reversed(meetings):
                    with st.expander(f"📌 **{meeting['filename']}** | {meeting['created_at']}", expanded=False):
                        col_summary, col_stats = st.columns([2, 1])
                        
                        with col_summary:
                            st.markdown("**Summary:**")
                            st.markdown(f"""
                            <div class="result-card">
                                {meeting["summary"][:300]}...
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with col_stats:
                            decisions_count = len(safe_parse_json(meeting.get("decisions", "[]")))
                            actions_count = len(safe_parse_json(meeting.get("actions", "[]")))
                            conflicts_count = len(safe_parse_json(meeting.get("conflicts", "[]")))
                            
                            st.metric("Decisions", decisions_count)
                            st.metric("Actions", actions_count)
                            st.metric("Conflicts", conflicts_count)
                        
                        st.divider()
                        
                        col_d, col_a, col_c = st.columns(3)
                        
                        with col_d:
                            st.markdown("**✅ Decisions:**")
                            decisions = safe_parse_json(meeting.get("decisions", "[]"))
                            if decisions:
                                for i, decision in enumerate(decisions, 1):
                                    st.markdown(f"• {decision}")
                            else:
                                st.caption("No decisions")
                        
                        with col_a:
                            st.markdown("**📋 Actions:**")
                            actions = safe_parse_json(meeting.get("actions", "[]"))
                            if actions:
                                for i, action in enumerate(actions, 1):
                                    st.markdown(f"• {action}")
                            else:
                                st.caption("No actions")
                        
                        with col_c:
                            st.markdown("**⚔️ Conflicts:**")
                            conflicts = safe_parse_json(meeting.get("conflicts", "[]"))
                            if conflicts:
                                for i, conflict in enumerate(conflicts, 1):
                                    st.markdown(f"• {conflict}")
                            else:
                                st.caption("None detected")
            else:
                st.info("📭 No meetings processed yet. Start by uploading a meeting recording!")
                st.markdown("👉 Go to the **Upload Meeting** tab to get started.")
        
        else:
            st.error(f"Error fetching meetings: {response.text}")
    
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")
        st.info("💡 Make sure the backend is running: `uvicorn main:app --reload`")

# ==============================
# ⚔️ Conflicts Section
# ==============================
with tab3:
    st.markdown("### ⚔️ Meeting Conflicts & Contradictions")
    
    try:
        response = requests.get(f"{API_URL}/conflicts/")
        
        if response.status_code == 200:
            conflicts = response.json()
            
            if conflicts:
                st.warning(f"⚠️ Found **{len(conflicts)} potential conflicts** across meetings")
                st.divider()
                
                for i, item in enumerate(conflicts, 1):
                    with st.expander(f"**⚠️ Conflict #{i}** • {item['filename']}", expanded=False):
                        col_type, col_context = st.columns([1, 2])
                        
                        with col_type:
                            conflict_type = item['conflict'].get('type', 'Unknown')
                            st.markdown(f"""
                            <div class="result-card">
                                **Type:** {conflict_type}
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with col_context:
                            st.markdown(f"""
                            <div class="result-card">
                                **Context:** {item['conflict'].get('context', 'No context available')}
                            </div>
                            """, unsafe_allow_html=True)
                        
                        st.markdown("**Conflicting Items:**")
                        items = item['conflict'].get('conflicting_items', [])
                        if items:
                            for j, conflict_item in enumerate(items, 1):
                                st.markdown(f"• {conflict_item}")
            else:
                st.success("✅ No conflicts detected in any meeting! Your team is in agreement.")
        
        else:
            st.error(f"Error fetching conflicts: {response.text}")
    
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")

# ==============================
# ✅ Decisions Section
# ==============================
with tab4:
    st.markdown("### ✅ Strategic Decisions")
    st.markdown("All key decisions made across your meetings")
    
    try:
        response = requests.get(f"{API_URL}/decisions/")
        
        if response.status_code == 200:
            decisions = response.json()
            
            if decisions:
                st.info(f"📊 **Total Decisions: {len(decisions)}**")
                st.divider()
                
                # Group by meeting
                by_meeting = {}
                for item in decisions:
                    meeting = item['filename']
                    if meeting not in by_meeting:
                        by_meeting[meeting] = []
                    by_meeting[meeting].append(item['decision'])
                
                for meeting, decs in by_meeting.items():
                    with st.expander(f"📌 **{meeting}** ({len(decs)} decisions)", expanded=False):
                        for j, dec in enumerate(decs, 1):
                            st.markdown(f"""
                            <div class="result-card">
                                <strong>{j}. {dec}</strong>
                            </div>
                            """, unsafe_allow_html=True)
            else:
                st.info("📭 No decisions recorded yet.")
        
        else:
            st.error(f"Error fetching decisions: {response.text}")
    
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")

# ==============================
# 📋 Actions Section
# ==============================
with tab5:
    st.markdown("### 📋 Action Items & Assignments")
    st.markdown("Track all action items and task assignments")
    
    try:
        response = requests.get(f"{API_URL}/actions/")
        
        if response.status_code == 200:
            actions = response.json()
            
            if actions:
                st.info(f"✏️ **Total Action Items: {len(actions)}**")
                st.divider()
                
                # Group by meeting
                by_meeting = {}
                for item in actions:
                    meeting = item['filename']
                    if meeting not in by_meeting:
                        by_meeting[meeting] = []
                    by_meeting[meeting].append(item['action'])
                
                for meeting, acts in by_meeting.items():
                    with st.expander(f"📌 **{meeting}** ({len(acts)} items)", expanded=False):
                        for j, act in enumerate(acts, 1):
                            st.markdown(f"""
                            <div class="result-card">
                                <strong>{j}. {act}</strong>
                            </div>
                            """, unsafe_allow_html=True)
            else:
                st.info("📭 No action items recorded yet.")
        
        else:
            st.error(f"Error fetching actions: {response.text}")
    
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")

# Footer
st.divider()
st.markdown("""
---
**🧠 Meeting Intelligence Engine** | AI-Powered Decision Extraction & Conflict Detection
""", unsafe_allow_html=True)
