import streamlit as st
from utils import (extract_text_from_pdf, clean_text, calculate_match_score,
                   find_missing_keywords, skill_gap)
from llm import get_ai_suggestions

st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 Resume Analyzer")
st.caption("Compare your resume with a job description and see what is missing.")

with st.sidebar:
    st.header("Inputs")
    resume = st.file_uploader("Upload resume (PDF)", type="pdf")
    st.caption("Your file is processed in memory and not stored.")
    job_desc = st.text_area("Paste the job description", height=300)
    analyze = st.button("Analyze", type="primary")

if not analyze:
    st.info("Upload a resume and paste a job description in the sidebar, then click Analyze.")
    st.stop()

if resume is None or not job_desc.strip():
    st.warning("Please upload a resume and paste a job description.")
    st.stop()

resume_text = extract_text_from_pdf(resume)
if not resume_text.strip():
    st.error("Could not read text from this PDF. Try a text-based PDF, not a scan.")
    st.stop()

resume_clean = clean_text(resume_text)
jd_clean = clean_text(job_desc)
score = calculate_match_score(resume_clean, jd_clean)
gap = skill_gap(resume_text, job_desc)
keywords = find_missing_keywords(resume_clean, jd_clean)

tab1, tab2, tab3 = st.tabs(["Score & skills", "AI suggestions", "Report"])

with tab1:
    st.metric("Match score", f"{score}%")
    st.progress(min(int(score), 100))
    if score >= 35:
        st.success("Strong match")
    elif score >= 20:
        st.warning("Moderate match")
    else:
        st.error("Low match: tailor your resume to the job's language")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("✅ Matched skills")
        st.write(", ".join(gap["matched"]) or "None found")
    with col2:
        st.subheader("❌ Missing skills")
        st.write(", ".join(gap["missing"]) or "None, great!")
    st.subheader("Other keywords to consider")
    st.write(", ".join(keywords))

with tab2:
    with st.spinner("Asking Gemini for suggestions..."):
        tips = get_ai_suggestions(resume_text, job_desc, gap["missing"])
    st.markdown(tips)

with tab3:
    report = (
        f"RESUME ANALYSIS REPORT\n\nMatch score: {score}%\n\n"
        f"Matched skills: {', '.join(gap['matched'])}\n"
        f"Missing skills: {', '.join(gap['missing'])}\n"
        f"Other keywords: {', '.join(keywords)}\n\n"
        f"AI suggestions:\n{tips}\n"
    )
    st.text(report)
    st.download_button("Download report", report, file_name="resume_report.txt")