import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)


def test_gemini():

    try:

        response = model.generate_content(
            "Say hello and tell me you are working."
        )

        return response.text

    except Exception as e:

        return f"Error: {e}"


def get_resume_feedback(
    resume_text,
    job_description
):

    prompt = f"""
Analyze the following resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Provide:

1. Match Analysis
2. Missing Skills
3. Resume Improvements
4. Interview Preparation Tips
"""

    try:

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception:

        return """
AI Feedback Temporarily Unavailable.

Suggested Improvements:
• Add Machine Learning projects
• Mention NLP experience
• Learn TensorFlow or PyTorch
• Build AI Agent applications
• Include Git and SQL skills

Interview Preparation:
• Review Python fundamentals
• Study ML algorithms
• Understand LLMs and AI Agents
"""