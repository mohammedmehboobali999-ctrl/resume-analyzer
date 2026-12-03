import re
import pdfplumber
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def extract_text_from_pdf(file):
    """Read every page of a PDF and return all the text."""
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def clean_text(text):
    """Lowercase, remove links/emails/symbols and common filler words."""
    text = text.lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)    # remove links
    text = re.sub(r"\S+@\S+", " ", text)             # remove emails
    text = re.sub(r"[^a-z0-9+#\s]", " ", text)       # keep c++ and c#
    words = [w for w in text.split() if w not in ENGLISH_STOP_WORDS]
    return " ".join(words)
def calculate_match_score(resume_clean, jd_clean):
    """Return similarity between resume and job description as a percentage."""
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform([resume_clean, jd_clean])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(score * 100, 1)


def find_missing_keywords(resume_clean, jd_clean, top_n=15):
    """Most important job-description words that are absent from the resume."""
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform([resume_clean, jd_clean])
    words = vectorizer.get_feature_names_out()
    jd_scores = matrix[1].toarray()[0]
    resume_words = set(resume_clean.split())

    ranked = sorted(zip(words, jd_scores), key=lambda x: x[1], reverse=True)
    return [w for w, s in ranked if s > 0 and w not in resume_words][:top_n]


SKILLS = [
    "python", "java", "sql", "javascript", "react", "fastapi", "streamlit",
    "flask", "pandas", "numpy", "pytorch", "tensorflow", "scikit-learn",
    "machine learning", "deep learning", "nlp", "genai", "rag", "embeddings",
    "vector database", "semantic search", "langchain", "llamaindex",
    "agents", "aws", "gcp", "azure", "docker", "git", "rest api",
    "data pipeline", "etl", "prompt engineering",
]


def find_skills(text):
    """Return the skills from SKILLS that appear in the text."""
    text = text.lower()
    found = []
    for skill in SKILLS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.append(skill)
    return found


def skill_gap(resume_text, jd_text):
    resume_skills = set(find_skills(resume_text))
    jd_skills = set(find_skills(jd_text))
    return {
        "matched": sorted(resume_skills & jd_skills),
        "missing": sorted(jd_skills - resume_skills),
    }