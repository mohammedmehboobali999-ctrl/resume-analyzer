import streamlit as st

st.title("Resume Analyzer")
st.write("Upload your resume and paste a job description.")

resume = st.file_uploader("Upload resume (PDF)", type="pdf")
job_desc = st.text_area("Paste the job description here")

if st.button("Analyze"):
    st.success("Coming soon: your match score!")