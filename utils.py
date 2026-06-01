from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pdfplumber
import re


# Extract text from PDF
def extract_text(pdf_file):

    try:
        text = ""

        with pdfplumber.open(pdf_file) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + " "

        return text.strip()

    except Exception as e:
        print("Error reading PDF:", e)
        return ""


# Calculate ATS Match Score
def calculate_match_score(resume_text, job_description):

    try:

        if not resume_text.strip():
            return 0

        documents = [
            resume_text,
            job_description
        ]

        tfidf = TfidfVectorizer()

        matrix = tfidf.fit_transform(documents)

        similarity = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )

        score = round(
            similarity[0][0] * 100,
            2
        )

        return min(score, 100)

    except Exception as e:
        print("Error calculating score:", e)
        return 0


# Find Missing Skills
def find_missing_skills(resume_text, skills):

    try:

        resume_text = resume_text.lower()

        # Remove special characters
        resume_text = re.sub(
            r'[^a-zA-Z0-9 ]',
            ' ',
            resume_text
        )

        missing = []

        for skill in skills:

            if skill.lower() not in resume_text:
                missing.append(skill)

        return missing

    except Exception as e:
        print("Error finding skills:", e)
        return []