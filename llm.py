import os
from google import genai

# Check aistudio.google.com for the current free model name
# and change this if it gives a "model not found" error.
MODEL = "gemini-3.5-flash-lite"


def get_ai_suggestions(resume_text, jd_text, missing_skills):
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    if not api_key:
        return "AI suggestions are off: GEMINI_API_KEY is not set."

    prompt = f"""You are a career coach reviewing a student's resume for a job.

RULES:
- Use ONLY facts already in the resume. Never invent experience, tools or numbers.
- If a skill is missing, say it is a learning gap. Do not pretend the candidate has it.

Give your answer in markdown with these sections:
1. **Top 3 strengths for this job**
2. **Top 3 gaps** (explain why each matters for this role)
3. **3 improved resume bullets** (rewrite existing bullets using the job's keywords, honestly)
4. **A 5-day learning plan** for the most important missing skills

SKILLS MISSING FROM THE RESUME: {", ".join(missing_skills) or "none"}

JOB DESCRIPTION:
{jd_text[:4000]}

RESUME:
{resume_text[:6000]}
"""
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=MODEL, contents=prompt)
        return response.text
    except Exception as e:
        return f"Could not get AI suggestions right now: {e}"