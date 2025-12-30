# Resume Screening & Skill Matching System

## 📌 Overview
This project implements an NLP-based resume screening system that analyzes resumes and job descriptions to compute a relevance score and identify skill gaps.  
The system automates the initial resume shortlisting process using text preprocessing, skill extraction, and similarity computation.

The application also provides a user-friendly web interface using Streamlit.

---

## 🎯 Objectives
- Automate resume screening using Natural Language Processing
- Extract technical skills from resumes and job descriptions
- Compute a meaningful match score between resumes and job requirements
- Rank multiple resumes for a given job description
- Visually highlight matched and missing skills

---

## 🛠️ Tools & Technologies
- **Programming Language:** Python  
- **NLP:** NLTK  
- **Machine Learning:** Scikit-learn  
- **UI Framework:** Streamlit  

---

## 🧠 System Architecture
1. Resume and job description are uploaded as text files
2. Text is preprocessed (lowercasing, punctuation removal, stopword removal)
3. Skills are extracted using a predefined skill vocabulary
4. Skill match score is calculated based on required job skills
5. Resumes are ranked based on the match score
6. Missing skills are highlighted visually in the UI

---

## ⚙️ Core Features
- ✅ Resume & Job Description preprocessing  
- ✅ Skill extraction using controlled vocabulary  
- ✅ Skill-based match score computation  
- ✅ Multiple resume upload & ranking  
- ✅ Visual highlighting of matched and missing skills  
- ✅ Interactive web interface  

---

## 📊 Match Score Calculation
The primary match score is calculated using the formula:

---

# Formula
Skill Match Score (%) = (Matched Skills / Required Job Skills) × 100

---

This approach ensures interpretability and aligns with real-world recruitment logic.

---

## 🧩 Skill Extraction Approach
The current system uses a **predefined skill list** to identify skills from resumes and job descriptions.

### Why predefined skills?
- Reduces ambiguity
- Ensures reliable and explainable results
- Easy to evaluate and demonstrate in academic settings

### Limitation
- Skills not present in the predefined list are not detected automatically

---

## 🔮 Future Enhancements
- Dynamic skill loading from external files (CSV / TXT)
- Automatic skill discovery using POS tagging
- Semantic skill matching using embeddings
- PDF and DOCX resume support
- Downloadable ranking reports
- Weighting of core vs optional skills

---

## 📂 Project Structure

Resume_Screening_NLP/
│
├── app.py # Streamlit UI
├── main.py # Pipeline execution
├── preprocess.py # Text preprocessing
├── extractor.py # Skill extraction logic
├── matcher.py # Skill match computation
├── skills.py # Predefined skill list
├── data/
│ ├── resumes/ # Resume text files
│ └── job_descriptions/ # Job description text files
└── README.md


---

## 🧪 How to Run the Project

### Install Dependencies
```bash
pip install -r requirements.txt
```

## Download NLTK Resources
import nltk
nltk.download('stopwords')

## Run the Web Application
streamlit run app.py

---

# Academic Relevance

This project demonstrates practical application of:

Text preprocessing

Information extraction

Similarity measurement

Explainable NLP systems

It is suitable for mini projects, lab submissions, and portfolio demonstrations.

---

# Conclusion

The Resume Screening & Skill Matching System provides an effective and interpretable approach to automated resume analysis.
While the current implementation relies on a predefined skill vocabulary, the architecture is extensible and can be enhanced using advanced NLP techniques.