from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pdfplumber
def extract_text(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text
def calculate_match_score(resume_text, job_description):

    documents = [resume_text, job_description]

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )

    return round(similarity[0][0] * 100, 2)
def find_missing_skills(resume_text, skills):

    resume_text = resume_text.lower()

    missing = []

    for skill in skills:

        if skill.lower() not in resume_text:
            missing.append(skill)

    return missing