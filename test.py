from utils import find_missing_skills

resume = """
Python Java React
"""

skills = [
    "Python",
    "Machine Learning",
    "NLP",
    "React"
]

missing = find_missing_skills(
    resume,
    skills
)

print(missing)