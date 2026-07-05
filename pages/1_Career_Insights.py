import streamlit as st
from utils.analyzer import extract_skills, match_roles, completeness_score, get_resource_suggestions
from utils.report_generator import generate_pdf_report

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
        font-size: 1.6rem;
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

    .score-panel {
        display: flex;
        align-items: center;
        gap: 2.2rem;
        background: linear-gradient(135deg, #fbfbff 0%, #ffffff 100%);
        border: 1px solid #eceef1;
        border-radius: 20px;
        padding: 2rem;
        flex-wrap: wrap;
    }
    .score-ring {
        width: 150px;
        height: 150px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    .score-ring-inner {
        width: 122px;
        height: 122px;
        background: #ffffff;
        border-radius: 50%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .score-ring-inner .val {
        font-size: 2rem;
        font-weight: 800;
        color: #111827;
        letter-spacing: -1px;
    }
    .score-ring-inner .max {
        font-size: 0.78rem;
        color: #9ca3af;
        font-weight: 600;
    }
    .score-verdict {
        font-size: 1.15rem;
        font-weight: 700;
        color: #111827;
        margin-bottom: 0.4rem;
    }
    .score-desc {
        font-size: 0.92rem;
        color: #6b7280;
        line-height: 1.55;
        max-width: 420px;
    }

    .check-item {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        font-size: 0.9rem;
        padding: 0.5rem 0;
        border-bottom: 1px solid #f3f4f6;
    }
    .check-item:last-child { border-bottom: none; }
    .check-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        flex-shrink: 0;
    }
    .check-dot.yes { background-color: #22c55e; }
    .check-dot.no { background-color: #ef4444; }
    .check-item.no-text { color: #9ca3af; }

    .skill-tag {
        display: inline-block;
        background-color: #eef2ff;
        color: #4338ca;
        border: 1px solid #e0e7ff;
        font-size: 0.85rem;
        font-weight: 600;
        padding: 0.4rem 0.9rem;
        border-radius: 999px;
        margin: 0.25rem 0.35rem 0.25rem 0;
    }

    .role-card {
        background-color: #ffffff;
        border: 1px solid #eceef1;
        border-radius: 16px;
        padding: 1.6rem 1.7rem;
        margin-bottom: 1rem;
    }
    .role-card-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.7rem;
    }
    .role-card h4 {
        font-size: 1.08rem;
        font-weight: 700;
        color: #111827;
        margin: 0;
    }
    .role-percent {
        font-size: 1.05rem;
        font-weight: 800;
        color: #6366f1;
    }
    .role-bar-track {
        width: 100%;
        height: 8px;
        background-color: #f0f1f5;
        border-radius: 999px;
        overflow: hidden;
        margin-bottom: 1rem;
    }
    .role-bar-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #6366f1, #a855f7);
    }
    .role-skill-row {
        font-size: 0.85rem;
        color: #6b7280;
        margin-top: 0.5rem;
    }
    .role-skill-row b { color: #374151; }
    .mini-tag {
        display: inline-block;
        font-size: 0.78rem;
        font-weight: 600;
        padding: 0.2rem 0.6rem;
        border-radius: 999px;
        margin: 0.15rem 0.25rem 0.15rem 0;
    }
    .mini-tag.have { background-color: #ecfdf5; color: #059669; }
    .mini-tag.need { background-color: #fef2f2; color: #dc2626; }

    .resource-item {
        background-color: #fbfbff;
        border: 1px solid #eceef1;
        border-radius: 12px;
        padding: 0.9rem 1.1rem;
        margin-bottom: 0.6rem;
        font-size: 0.9rem;
        color: #374151;
    }
    .resource-item b { color: #4338ca; }

    hr { margin: 2rem 0 !important; border-color: #eceef1 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="section-tag">Analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Career Intelligence Report</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">A structured evaluation of your resume — completeness, skill inventory, and recommended career paths.</div>', unsafe_allow_html=True)

if "resume_text" not in st.session_state or not st.session_state.get("resume_text"):
    st.info("No resume data found. Please go to the Home page and upload your resume first.")
else:
    resume_text = st.session_state["resume_text"]
    email = st.session_state.get("email")
    phone = st.session_state.get("phone")

    found_skills = extract_skills(resume_text)
    role_matches = match_roles(found_skills)
    score, breakdown = completeness_score(resume_text, email, phone, found_skills)

    if score >= 80:
        verdict = "Strong resume"
        desc = "Your resume covers the key elements recruiters look for. Minor refinements could push this even further."
    elif score >= 55:
        verdict = "Good, with room to improve"
        desc = "You're covering the basics, but a few missing elements are holding your score back. Check the breakdown below."
    else:
        verdict = "Needs work"
        desc = "Several important elements are missing. Focus on the unchecked items below to significantly improve this score."

    angle = round(score * 3.6)

    st.markdown(f"""
    <div class="score-panel">
        <div class="score-ring" style="background: conic-gradient(#6366f1 {angle}deg, #eceef1 {angle}deg);">
            <div class="score-ring-inner">
                <div class="val">{score}</div>
                <div class="max">out of 100</div>
            </div>
        </div>
        <div>
            <div class="score-verdict">{verdict}</div>
            <div class="score-desc">{desc}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("View Resume Completeness Checklist"):
        for item, passed in breakdown.items():
            dot_class = "yes" if passed else "no"
            text_class = "" if passed else "no-text"
            st.markdown(f"""
            <div class="check-item {text_class}">
                <div class="check-dot {dot_class}"></div>
                {item}
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    st.markdown('<div class="section-tag">Detected</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Skill Inventory</div>', unsafe_allow_html=True)
    if found_skills:
        tags_html = "".join([f'<span class="skill-tag">{skill}</span>' for skill in found_skills])
        st.markdown(tags_html, unsafe_allow_html=True)
    else:
        st.write("No known skills detected. Consider adding a dedicated Skills section listing your tools and technologies.")

    st.divider()

    st.markdown('<div class="section-tag">Recommendations</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Recommended Career Paths</div>', unsafe_allow_html=True)

    all_missing = []
    for role in role_matches:
        matched_tags = "".join([f'<span class="mini-tag have">{s}</span>' for s in role["matched_skills"]]) or "<span style='color:#9ca3af; font-size:0.85rem;'>None yet</span>"
        missing_tags = "".join([f'<span class="mini-tag need">{s}</span>' for s in role["missing_skills"]]) or "<span style='color:#9ca3af; font-size:0.85rem;'>None — fully matched</span>"
        all_missing.extend(role["missing_skills"])

        st.markdown(f"""
        <div class="role-card">
            <div class="role-card-top">
                <h4>{role['role']}</h4>
                <div class="role-percent">{role['match_percent']}%</div>
            </div>
            <div class="role-bar-track">
                <div class="role-bar-fill" style="width: {role['match_percent']}%;"></div>
            </div>
            <div class="role-skill-row"><b>Skills you have:</b><br>{matched_tags}</div>
            <div class="role-skill-row"><b>Skill Gap:</b><br>{missing_tags}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # ---- Skill Gap Analysis with resources ----
    st.markdown('<div class="section-tag">Next Steps</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Skill Gap Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Where to start closing the gaps found above.</div>', unsafe_allow_html=True)

    top_role = role_matches[0] if role_matches else None
    if top_role and top_role["missing_skills"]:
        resources = get_resource_suggestions(top_role["missing_skills"])
        if resources:
            for skill, resource in resources:
                st.markdown(f"""
                <div class="resource-item"><b>{skill}</b> — try {resource}.</div>
                """, unsafe_allow_html=True)
        else:
            st.write("No curated resources available for this specific gap yet — search official documentation or a platform like Coursera for these skills.")
    else:
        st.write("You're already matching well against your top recommended role — no urgent gaps to close.")

    st.divider()

    # ---- Real PDF export ----
    st.markdown('<div class="section-tag">Export</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Download Your Report</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">A PDF summary of your score, skills, and recommended career paths.</div>', unsafe_allow_html=True)

    pdf_bytes = generate_pdf_report(email, phone, score, breakdown, found_skills, role_matches)
    st.download_button(
        label="Download PDF Report",
        data=pdf_bytes,
        file_name="career_intelligence_report.pdf",
        mime="application/pdf"
    )