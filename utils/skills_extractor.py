
import re

SKILLS_LIST = [
    # Programming
    "Python", "Java", "C++", "C", "SQL",

    # Data Science
    "NumPy", "Pandas", "Statistics",
    "Data Analysis", "Data Visualization",
    "Excel", "Power BI",

    # Machine Learning
    "Machine Learning", "Deep Learning",
    "Scikit-learn", "TensorFlow", "PyTorch",
    "Regression", "Classification",
    "Model Evaluation",

    # AI
    "Artificial Intelligence",
    "Natural Language Processing",
    "Computer Vision", "Generative AI",

    # Development
    "Streamlit", "Flask", "FastAPI",
    "Git", "GitHub", "REST API",

    # Databases
    "MySQL", "PostgreSQL", "MongoDB"
]

SKILL_ALIASES = {
    "Machine Learning": ["ML"],
    "Artificial Intelligence": ["AI"],
    "Natural Language Processing": ["NLP"],
    "Deep Learning": ["DL"],
    "Scikit-learn": ["Scikit Learn", "sklearn"],
    "Computer Vision": ["CV"],
    "Generative AI": ["Gen AI", "GenAI"],
    "Power BI": ["PowerBI"]
}


def extract_skills(text):

    if not text:
        return []

    found_skills = []
    text = text.lower()

    for skill in SKILLS_LIST:

        variations = [skill]
        variations.extend(SKILL_ALIASES.get(skill, []))

        for variation in variations:

            pattern = (
                r'(?<!\w)' +
                re.escape(variation.lower()) +
                r'(?!\w)'
            )

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return found_skills
