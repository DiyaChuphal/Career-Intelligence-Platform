import streamlit as st
from utils.parser import extract_text_from_file, extract_email, extract_phone

# ---- Global CSS ----
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    .main {
        background-color: #fafafa;
    }

    /* ---- Top nav bar ---- */
    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-bottom: 1.5rem;
        border-bottom: 1px solid #eceef1;
        margin-bottom: 1rem;
    }
    .brand {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        font-size: 1.05rem;
        font-weight: 800;
        color: #111827;
        letter-spacing: -0.3px;
    }
    .brand-mark {
        width: 32px;
        height: 32px;
        border-radius: 9px;
        background: linear-gradient(135deg, #6366f1, #a855f7);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 800;
        font-size: 0.95rem;
    }
    .nav-links {
        display: flex;
        gap: 1.8rem;
        font-size: 0.88rem;
        font-weight: 600;
        color: #6b7280;
    }

    /* ---- Hero ---- */
    .hero {
        text-align: center;
        padding: 3.5rem 1rem 3rem 1rem;
        position: relative;
    }
    .hero .eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        color: #6366f1;
        background-color: #eef2ff;
        border: 1px solid #e0e7ff;
        padding: 0.4rem 1rem;
        border-radius: 999px;
        margin-bottom: 1.4rem;
    }
    .hero h1 {
        font-size: 3.3rem;
        font-weight: 900;
        color: #0f1117;
        letter-spacing: -1.5px;
        line-height: 1.12;
        margin-bottom: 1.1rem;
    }
    .hero h1 span {
        background: linear-gradient(90deg, #6366f1, #a855f7, #ec4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero p {
        font-size: 1.15rem;
        color: #6b7280;
        font-weight: 400;
        max-width: 580px;
        margin: 0 auto;
        line-height: 1.65;
    }

    /* ---- Stat strip ---- */
    .stat-strip {
        display: flex;
        justify-content: center;
        gap: 3rem;
        margin: 2.5rem 0 0.5rem 0;
        flex-wrap: wrap;
    }
    .stat {
        text-align: center;
    }
    .stat .num {
        font-size: 1.8rem;
        font-weight: 800;
        color: #111827;
        letter-spacing: -0.5px;
    }
    .stat .label {
        font-size: 0.82rem;
        color: #9ca3af;
        font-weight: 500;
        margin-top: 0.1rem;
    }

    /* ---- Cards ---- */
    .card {
        background-color: #ffffff;
        border: 1px solid #eceef1;
        border-radius: 16px;
        padding: 2rem 1.7rem;
        text-align: left;
        height: 100%;
        transition: all 0.25s ease;
        position: relative;
        overflow: hidden;
    }
    .card:hover {
        border-color: #d9d9ff;
        box-shadow: 0 12px 28px rgba(99, 102, 241, 0.1);
        transform: translateY(-3px);
    }
    .card .icon-badge {
        width: 46px;
        height: 46px;
        border-radius: 12px;
        background: linear-gradient(135deg, #6366f1, #a855f7);
        margin-bottom: 1.1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.3rem;
    }
    .card h3 {
        font-size: 1.1rem;
        font-weight: 700;
        color: #111827;
        margin-bottom: 0.5rem;
        letter-spacing: -0.2px;
    }
    .card p {
        font-size: 0.93rem;
        color: #6b7280;
        line-height: 1.6;
        margin: 0;
    }

    /* ---- Section headers ---- */
    .section-tag {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        color: #a855f7;
        margin-bottom: 0.5rem;
    }
    .section-title {
        font-size: 1.5rem;
        font-weight: 800;
        color: #111827;
        letter-spacing: -0.4px;
        margin-bottom: 0.3rem;
    }
    .section-sub {
        font-size: 0.96rem;
        color: #6b7280;
        margin-bottom: 1.5rem;
    }

    /* ---- Upload container ---- */
    .upload-wrapper {
        background: linear-gradient(180deg, #ffffff 0%, #fbfbff 100%);
        border-radius: 20px;
        padding: 2.2rem;
        border: 1px solid #eceef1;
        box-shadow: 0 4px 20px rgba(17, 24, 39, 0.03);
    }
    [data-testid="stFileUploader"] {
        background-color: #fbfbfe;
        border: 1.5px dashed #c7cdf7;
        border-radius: 14px;
        padding: 1.6rem;
        transition: border-color 0.2s ease, background-color 0.2s ease;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #8b5cf6;
        background-color: #f5f4ff;
    }
    [data-testid="stFileUploader"] section {
        border: none;
        background: transparent;
    }

    /* ---- Result cards ---- */
    .result-grid {
        display: flex;
        gap: 1rem;
        margin-top: 0.5rem;
        flex-wrap: wrap;
    }
    .result-card {
        flex: 1;
        min-width: 220px;
        background-color: #ffffff;
        border: 1px solid #eceef1;
        border-radius: 14px;
        padding: 1.3rem 1.4rem;
    }
    .result-card .r-label {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        color: #9ca3af;
        margin-bottom: 0.4rem;
    }
    .result-card .r-value {
        font-size: 1.05rem;
        font-weight: 700;
        color: #111827;
        word-break: break-word;
    }
    .result-card.found {
        border-left: 3px solid #22c55e;
    }
    .result-card.missing {
        border-left: 3px solid #ef4444;
    }

    /* ---- Success/info boxes ---- */
    [data-testid="stAlert"] {
        border-radius: 10px;
        font-size: 0.92rem;
    }

    /* ---- Text area (resume preview) ---- */
    textarea {
        border-radius: 12px !important;
        font-family: 'Inter', monospace !important;
        font-size: 0.85rem !important;
        border: 1px solid #eceef1 !important;
    }

    /* ---- Divider spacing ---- */
    hr {
        margin: 2rem 0 !important;
        border-color: #eceef1 !important;
    }

    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---- Top bar ----
st.markdown("""
<div class="topbar">
    <div class="brand">
        <div class="brand-mark">CI</div>
        Career Intelligence
    </div>
    <div class="nav-links">
        <span>Home</span>
        <span>Insights</span>
        <span>About</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- Hero Section ----
st.markdown("""
<div class="hero">
    <div class="eyebrow">&#9679; AI-Powered Career Analysis</div>
    <h1>Understand your resume<br><span>like never before</span></h1>
    <p>Upload your resume and get instant, data-driven insights into your career profile — structured, accurate, and actionable.</p>
</div>
""", unsafe_allow_html=True)

# ---- Stat strip ----
st.markdown("""
<div class="stat-strip">
    <div class="stat"><div class="num">30+</div><div class="label">Skills Tracked</div></div>
    <div class="stat"><div class="num">10</div><div class="label">Career Paths</div></div>
    <div class="stat"><div class="num">&lt;5s</div><div class="label">Analysis Time</div></div>
    <div class="stat"><div class="num">100%</div><div class="label">Private &amp; Local</div></div>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ---- Feature Cards ----
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="card">
        <div class="icon-badge">&#128196;</div>
        <h3>Resume Parsing</h3>
        <p>Extract structured data from any resume in seconds, with high accuracy.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="icon-badge">&#9993;</div>
        <h3>Contact Extraction</h3>
        <p>Automatically identify email addresses and phone numbers from raw text.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="icon-badge">&#127919;</div>
        <h3>Career Insights</h3>
        <p>Receive personalized, actionable recommendations based on your profile.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")
st.divider()

# ---- Resume Upload ----
st.markdown('<div class="section-tag">Get Started</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Upload Your Resume</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">PDF, JPG, or PNG — up to 10MB. Your file is processed locally and never leaves this session.</div>', unsafe_allow_html=True)

st.markdown('<div class="upload-wrapper">', unsafe_allow_html=True)
uploaded_file = st.file_uploader(
    "Choose a PDF or image file",
    type=["pdf", "png", "jpg", "jpeg"],
    label_visibility="collapsed"
)
st.markdown('</div>', unsafe_allow_html=True)

if uploaded_file is not None:
    st.write("")
    st.success(f"Uploaded: {uploaded_file.name} ({uploaded_file.size:,} bytes)")

    with st.spinner("Analyzing resume..."):
        resume_text = extract_text_from_file(uploaded_file)
        email = extract_email(resume_text)
        phone = extract_phone(resume_text)
        st.session_state["resume_text"] = resume_text
        st.session_state["email"] = email
        st.session_state["phone"] = phone

    st.divider()
    st.markdown('<div class="section-tag">Step 2</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Extracted Information</div>', unsafe_allow_html=True)

    email_class = "found" if email else "missing"
    phone_class = "found" if phone else "missing"

    st.markdown(f"""
    <div class="result-grid">
        <div class="result-card {email_class}">
            <div class="r-label">Email Address</div>
            <div class="r-value">{email if email else "Not found"}</div>
        </div>
        <div class="result-card {phone_class}">
            <div class="r-label">Phone Number</div>
            <div class="r-value">{phone if phone else "Not found"}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.divider()
    st.markdown('<div class="section-tag">Step 3</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Resume Preview</div>', unsafe_allow_html=True)
    st.text_area("Extracted text", resume_text, height=300, label_visibility="collapsed")

    st.info("Head to **Career Insights** in the sidebar to see your skills, role matches, and completeness score.")

else:
    st.write("")
    st.info("Please upload a PDF, JPG, or PNG resume to continue.")

st.write("")
st.divider()
st.caption("Career Intelligence Platform — built with Streamlit")