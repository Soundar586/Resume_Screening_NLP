"""
extractor.py
------------
Extracts relevant skills from cleaned text
using keyword-based matching.
"""

from skills import SKILLS

def extract_skills(text):
    """
    Identifies skills present in the given text.
    """

    extracted_skills = []

    for skill in SKILLS:
        if skill in text:
            extracted_skills.append(skill)

    # Remove duplicates
    return list(set(extracted_skills))
