from utils import *

resume = extract_text_from_pdf("sample_resume.pdf")
jd = open("jd.txt", encoding="utf-8").read()

print("Score:", calculate_match_score(clean_text(resume), clean_text(jd)))
print("Missing keywords:", find_missing_keywords(clean_text(resume), clean_text(jd)))
print("Skills:", skill_gap(resume, jd))