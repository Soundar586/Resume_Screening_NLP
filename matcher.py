"""
matcher.py
----------
Computes similarity between resume and
job description using TF-IDF and cosine similarity.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_score(resume_text, job_text):
    """
    Returns similarity score between resume and job description.
    """

    documents = [resume_text, job_text]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(similarity[0][0] * 100, 2)

def calculate_skill_match_score(resume_skills, job_skills):
    """
    Calculates percentage of job skills matched by resume.
    """

    if not job_skills:
        return 0.0

    matched = set(resume_skills) & set(job_skills)
    score = (len(matched) / len(job_skills)) * 100

    return round(score, 2)
