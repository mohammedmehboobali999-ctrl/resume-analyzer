import streamlit as st
from utils import extract_text_from_pdf, clean_text

st.title("Resume Analyzer")
st.write("Upload your resume and paste a job description.")

resume = st.file_uploader("Upload resume (PDF)", type="pdf")
job_desc = st.text_area("Paste the job description here")

if st.button("Analyze"):
    if resume is None or not job_desc.strip():
        st.warning("Please upload a resume and paste a job description.")
    else:
        resume_text = extract_text_from_pdf(resume)
        if not resume_text.strip():
            st.error("Could not read text from this PDF. Try a text-based PDF.")
        else:
            with st.expander("Extracted resume text"):
                st.text(resume_text)
            with st.expander("Cleaned resume text"):
                st.text(clean_text(resume_text))
            with st.expander("Cleaned job description"):
                st.text(clean_text(job_desc))
            st.success("Text processed. Scoring comes tomorrow!")