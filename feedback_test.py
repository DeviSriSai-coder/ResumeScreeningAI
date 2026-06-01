from gemini_helper import get_resume_feedback

resume = """
Python, Java, SQL, React
"""

job = """
Looking for candidates with Python, Machine Learning,
NLP, Deep Learning and AI Agent experience.
"""

result = get_resume_feedback(
    resume,
    job
)

print(result)