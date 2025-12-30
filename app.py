import streamlit as st
import pdfplumber

from preprocess import preprocess_text
from extractor import extract_skills
from matcher import calculate_skill_match_score

# ---------- PDF Text Extraction ----------
def extract_text_from_pdf(file):
    """Extract text from PDF file using pdfplumber"""
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

# ---------- Theme Configuration ----------
def apply_theme(theme):
    if theme == "Dark":
        st.markdown("""
        <style>
        .stApp {
            background-color: #0e1117;
            color: #fafafa;
        }
        .stMarkdown, .stText, .stHeader, .stSubheader {
            color: #fafafa;
        }
        .stButton>button {
            background-color: #262730;
            color: #fafafa;
            border: 1px solid #4f4f4f;
        }
        .stButton>button:hover {
            background-color: #3c3c3c;
        }
        .stTextInput>div>div>input, .stFileUploader>div>div>div {
            background-color: #262730;
            color: #fafafa;
            border: 1px solid #4f4f4f;
        }
        .metric-container {
            background-color: #262730;
            border: 1px solid #4f4f4f;
            border-radius: 5px;
            padding: 10px;
        }
        </style>
        """, unsafe_allow_html=True)
    else:  # Light theme
        st.markdown("""
        <style>
        .stApp {
            background-color: #ffffff;
            color: #262730;
        }
        .stMarkdown, .stText, .stHeader, .stSubheader {
            color: #262730;
        }
        .stButton>button {
            background-color: #f0f2f6 !important;
            color: #262730 !important;
            border: 1px solid #d1d5db !important;
        }
        .stButton>button:hover {
            background-color: #e5e7eb !important;
        }
        /* File uploader buttons - multiple selectors to ensure coverage */
        .stFileUploader button,
        .stFileUploader>div>button,
        .stFileUploader>div>div>button,
        .stFileUploader>div>div>div>button,
        button[data-testid*="file-uploader"],
        button[kind="secondary"] {
            background-color: #f0f2f6 !important;
            color: #262730 !important;
            border: 1px solid #d1d5db !important;
            border-radius: 4px !important;
            padding: 8px 16px !important;
            font-weight: normal !important;
        }
        .stFileUploader button:hover,
        .stFileUploader>div>button:hover,
        .stFileUploader>div>div>button:hover,
        .stFileUploader>div>div>div>button:hover,
        button[data-testid*="file-uploader"]:hover,
        button[kind="secondary"]:hover {
            background-color: #e5e7eb !important;
            border-color: #9ca3af !important;
        }
        .stTextInput>div>div>input {
            background-color: #ffffff !important;
            color: #262730 !important;
            border: 1px solid #d1d5db !important;
        }
        .metric-container {
            background-color: #f0f2f6;
            border: 1px solid #e0e0e0;
            border-radius: 5px;
            padding: 10px;
        }
        </style>
        """, unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Settings")
    theme = st.selectbox(
        "Choose Theme",
        ["Light", "Dark"],
        index=0,
        help="Select your preferred theme"
    )

# Apply the selected theme
apply_theme(theme)

# ---------- Page Config ----------
st.set_page_config(
    page_title="Resume Screening System",
    page_icon="📄",
    layout="centered"
)

st.title("📄 Resume Screening System")
st.write("Upload multiple resumes and rank them against a job description using NLP")

st.divider()

# ---------- File Upload ----------
resume_files = st.file_uploader(
    "Upload Multiple Resumes (TXT or PDF files)",
    type=["txt", "pdf"],
    accept_multiple_files=True
)

job_file = st.file_uploader(
    "Upload Job Description (TXT or PDF file)",
    type=["txt", "pdf"]
)

# ---------- Analyze Button ----------
if st.button("🔍 Analyze & Rank Resumes"):

    if not resume_files or job_file is None:
        st.warning("Please upload resumes and a job description.")
    else:
        # Extract text from job description file
        if job_file.name.lower().endswith('.pdf'):
            job_text = extract_text_from_pdf(job_file)
        else:
            job_text = job_file.read().decode("utf-8")

        clean_job = preprocess_text(job_text)
        job_skills = extract_skills(clean_job)

        results = []

        # ---------- Process Each Resume ----------
        for resume in resume_files:
            # Extract text from resume file
            if resume.name.lower().endswith('.pdf'):
                resume_text = extract_text_from_pdf(resume)
            else:
                resume_text = resume.read().decode("utf-8")

            clean_resume = preprocess_text(resume_text)

            resume_skills = extract_skills(clean_resume)
            skill_score = calculate_skill_match_score(resume_skills, job_skills)


            missing_skills = list(set(job_skills) - set(resume_skills))

            results.append({
                "name": resume.name,
                "score": skill_score,
                "resume_skills": resume_skills,
                "missing_skills": missing_skills
            })

        # ---------- Rank Resumes ----------
        results = sorted(results, key=lambda x: x["score"], reverse=True)

        st.subheader("🏆 Ranked Resumes")

        for idx, res in enumerate(results, start=1):
            st.markdown(f"### #{idx} — {res['name']}")
            with st.container():
                st.markdown('<div class="metric-container">', unsafe_allow_html=True)
                st.metric("Match Score", f"{res['score']} %")
                st.markdown('</div>', unsafe_allow_html=True)

            # Add green progress bar for visual ranking percentage (only if score > 0)
            if res['score'] > 0:
                progress_bar = st.progress(int(res['score']))
                st.markdown("""
                <style>
                .stProgress > div > div > div > div {
                    background-color: #00ff00 !important;
                }
                .stProgress > div > div > div {
                    background-color: #f0f0f0 !important;
                }
                </style>
                """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("###  Matched Skills:")
                if res["resume_skills"]:
                    for skill in res["resume_skills"]:
                        st.write(f"• {skill}")
                else:
                    st.write("No matching skills found.")

            with col2:
                st.markdown("###  Missing Skills:")
                if res["missing_skills"]:
                    for skill in res["missing_skills"]:
                        st.write(f"• {skill}")
                else:
                    st.write("No missing skills 🎯 Excellent match")

            st.divider()
