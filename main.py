"""
main.py
-------
Main execution file for Resume Screening & Skill Matching System
(using file-based input)
"""
from preprocess import preprocess_text
from extractor import extract_skills
from matcher import calculate_match_score

# ---------- Utility Function ----------
def read_text_file(file_path):
    """
    Reads and returns text content from a file.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

# ---------- File Paths ----------
resume_path = "data/resume/resume_01.txt"
job_path = "data/job_description/jd_01.txt"

# ---------- Read Files ----------
resume_text = read_text_file(resume_path)
job_text = read_text_file(job_path)

# ---------- Preprocess ----------
clean_resume = preprocess_text(resume_text)
clean_job = preprocess_text(job_text)

# ---------- Skill Extraction ----------
resume_skills = extract_skills(clean_resume)
job_skills = extract_skills(clean_job)

# ---------- Matching ----------
match_score = calculate_match_score(clean_resume, clean_job)

# ---------- Output ----------
print("\n📄 Resume Skills:")
print(resume_skills)

print("\n📄 Job Required Skills:")
print(job_skills)

print("\n✅ Match Score:")
print(f"{match_score} %")

missing_skills = set(job_skills) - set(resume_skills)

print("\n❌ Missing Skills:")
print(list(missing_skills))
