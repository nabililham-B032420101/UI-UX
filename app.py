import streamlit as st

# Page Configuration for a Professional Look
st.set_page_config(page_title="T-Hub | AI-Powered Tender System", layout="wide")

# Custom CSS to mimic a clean banking app vibe
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2632/2632281.png", width=50) # Placeholder logo
st.sidebar.title("T-Hub Vendor")
st.sidebar.caption("Secured by AI Verification")
menu = st.sidebar.selectbox("Navigation", ["Overview", "Submit Tender", "AI Document Audit", "Settings"])

if menu == "Overview":
    st.title("Vendor Dashboard")
    st.write("Welcome back, **Global Venture Corp.**")
    
    # Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Active Tenders", "12")
    col2.metric("Pending Actions", "2", delta="-1")
    col3.metric("Successful Bids", "4")

    st.divider()
    
    # Recent Activity with AI Status
    st.subheader("Recent Submission Status")
    st.info("🤖 **AI Status:** Document verification for *Project Alpha-2026* is 85% complete.")
    
    # Dummy Table
    st.table({
        "Project Name": ["Infrastructure Phase 1", "IT System Upgrade", "Office Supplies"],
        "Deadline": ["20 April 2026", "05 May 2026", "12 May 2026"],
        "Status": ["Under Review", "Draft", "AI Flagged (Action Required)"]
    })

elif menu == "Submit Tender":
    st.title("New Tender Submission")
    st.write("Please upload your documents below. Our AI will scan for clarity and completeness.")
    
    tender_id = st.text_input("Tender Reference Number", placeholder="e.g., TNDR-2026-001")
    doc_type = st.selectbox("Document Category", ["Technical Proposal", "Financial Statement", "Compliance Form"])
    
    uploaded_file = st.file_uploader("Drop PDF or Image here", type=["pdf", "png", "jpg"])
    
    if uploaded_file:
        with st.spinner('AI is analyzing document quality...'):
            import time
            time.sleep(2) # Simulating AI scan
            st.success("✅ File uploaded successfully!")
            st.warning("⚠️ **AI Insight:** We detected a blurry stamp on Page 5. Please ensure all official seals are clearly visible to avoid disqualification.")

elif menu == "AI Document Audit":
    st.title("AI Audit Logs")
    st.write("Detailed breakdown of AI flags and document health.")
    st.error("Document: *Financial_Report_v1.pdf* - Missing Signature on Appendix B.")