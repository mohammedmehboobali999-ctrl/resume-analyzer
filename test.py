from utils import extract_text_from_pdf, clean_text

raw = extract_text_from_pdf("sample_resume.pdf")
print("RAW TEXT:\n", raw[:500])
print("\nCLEANED TEXT:\n", clean_text(raw)[:500])