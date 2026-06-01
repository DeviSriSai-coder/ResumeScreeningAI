import streamlit as st
from utils import extract_text, calculate_match_score, find_missing_skills
from gemini_helper import get_resume_feedback

st.title("AI Resume Screening System")

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description Here"
)

skills = [
    "Python",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "TensorFlow",
    "PyTorch",
    "SQL",
    "Git",
    "LLM",
    "AI Agents"
]

if uploaded_file and job_description:

    if st.button("Analyze Resume"):

        # Extract Resume Text
        resume_text = extract_text(uploaded_file)

        # Calculate Score
        score = calculate_match_score(
            resume_text,
            job_description
        )

        # ATS Score Display
        st.subheader("ATS Match Score")

        st.progress(int(score))

        st.success(f"{score}% Match")

        # Missing Skills
        missing = find_missing_skills(
            resume_text,
            skills
        )

        st.subheader("Missing Skills")

        if missing:
            for skill in missing:
                st.write(f"❌ {skill}")
        else:
            st.write("✅ No missing skills found")

        # Resume Preview
        st.subheader("Resume Preview")

        if resume_text:
            st.write(resume_text[:1000])
        else:
            st.warning(
        "No text could be extracted from the PDF.")

        # Gemini Feedback
        st.subheader("AI Resume Feedback")

        with st.spinner("Generating AI feedback..."):

            feedback = get_resume_feedback(
                resume_text,
                job_description
            )

            st.write(feedback)