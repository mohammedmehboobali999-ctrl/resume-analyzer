# Resume Analyzer

A Streamlit web app that compares a PDF resume against a job description to calculate a match score, identify skill gaps, and generate grounded AI improvement suggestions.

**Live demo:** *(Deploying on Streamlit Community Cloud — link coming next)*

![Match Score and Skills](screenshots/score.png)

## Features

- **PDF text extraction:** Parses text-based PDF resumes in memory using `pdfplumber` without storing user files.
- **Match scoring:** Computes resume-to-JD similarity using TF-IDF vectorization and cosine similarity (`scikit-learn`).
- **Skill gap detection:** Flags matched technical skills, missing skills, and additional keywords to consider.
- **Grounded GenAI feedback:** Uses the Gemini API (`google-genai` SDK) with strict prompt grounding so suggestions rely only on facts present in the resume—treating missing skills as learning gaps rather than fabricating experience.
- **Graceful fallback & validation:** Handles empty inputs, scanned image PDFs, and missing API keys without crashing.
- **Exportable report:** Generates a downloadable `.txt` summary combining scores, skill gaps, and AI recommendations.

## Screenshots

### AI Suggestions
![AI Suggestions](screenshots/ai.png)

### Downloadable Report
![Downloadable Report](screenshots/report.png)

## How It Works

1. Resume text is extracted from the uploaded PDF and cleaned (lowercasing, punctuation cleanup, and stop-word removal).
2. Both the cleaned resume and job description are converted into TF-IDF vectors.
3. Cosine similarity calculates the overall match percentage.
4. A curated technical skills list is matched against both texts to separate matched skills from gaps.
5. The Gemini API (`gemini-3.5-flash-lite`) generates top strengths, gaps, honestly rewritten resume bullets, and a 5-day learning plan.

## Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **PDF Parsing:** pdfplumber
- **Scoring & NLP:** scikit-learn (TF-IDF, cosine similarity)
- **Generative AI:** Google Gemini API (`google-genai`)

## Run Locally

```bash
git clone [https://github.com/mohammedmehboobali999-ctrl/resume-analyzer.git](https://github.com/mohammedmehboobali999-ctrl/resume-analyzer.git)
cd resume-analyzer
python -m venv venv

# Activate virtual environment
# Windows (Git Bash):
source venv/Scripts/activate
# Mac / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

Set your Gemini API key *(optional—core scoring still works without it)*:

```bash
# Windows (Command Prompt)
setx GEMINI_API_KEY "your_api_key_here"

# Mac / Linux
export GEMINI_API_KEY="your_api_key_here"
```

Launch the app:

```bash
streamlit run app.py
```

## Limitations

- Works only with text-based PDFs (scanned image PDFs are rejected with an error message).
- TF-IDF measures keyword overlap rather than semantic meaning, so equivalent terms written differently may lower the score.
- Skill gap matching relies on a fixed skills list that can be expanded over time.

## Future Work

- Replace TF-IDF scoring with sentence embeddings and semantic search.
- Add a LangChain workflow to iteratively tailor resume bullets section by section.
- Separate the scoring and LLM logic into a FastAPI backend.