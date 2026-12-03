import streamlit as st
from utils import (extract_text_from_pdf, clean_text, calculate_match_score,
                   find_missing_keywords, skill_gap)

st.set_page_config(page_title="Resume Analyzer", page_icon="📄")
st.title("Resume Analyzer")
st.write("Upload your resume and paste a job description to see how well you match.")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste the job description", height=250)

if st.button("Analyze"):
    if not uploaded_file or not job_desc.strip():
        st.warning("Please upload a resume and paste a job description.")
    else:
        resume_text = extract_text_from_pdf(uploaded_file)
        resume_clean = clean_text(resume_text)
        jd_clean = clean_text(job_desc)

        score = calculate_match_score(resume_clean, jd_clean)
        gap = skill_gap(resume_text, job_desc)
        keywords = find_missing_keywords(resume_clean, jd_clean)

        st.metric("Match score", f"{score}%")
        st.progress(min(int(score), 100))

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Matched skills")
            st.write(", ".join(gap["matched"]) or "None found")
        with col2:
            st.subheader("Missing skills")
            st.write(", ".join(gap["missing"]) or "None, great!")

        st.subheader("Other important keywords to consider")
        st.write(", ".join(keywords))

        st.subheader("Suggestions")
        if gap["missing"]:
            st.write("Add these skills to your resume only if you really have them: "
                     + ", ".join(gap["missing"]))
        if score < 30:
            st.write("Rewrite your summary and bullets to reflect the job's language.")
        else:
            st.write("Good alignment. Focus on adding measurable results to your bullets.")