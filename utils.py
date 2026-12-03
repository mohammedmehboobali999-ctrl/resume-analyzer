import re
import pdfplumber
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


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