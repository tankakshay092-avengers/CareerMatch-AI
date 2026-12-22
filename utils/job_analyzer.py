
from utils.skills_extractor import extract_skills


def analyze_job_description(job_description):

    if not job_description or not job_description.strip():
        return []

    required_skills = extract_skills(job_description)

    return list(dict.fromkeys(required_skills))


def calculate_match(resume_skills, required_skills):

    resume_set = {
        skill.strip().lower()
        for skill in resume_skills
        if skill.strip()
    }

    required_skills = list(dict.fromkeys(
        skill for skill in required_skills if skill.strip()
    ))

    matched_skills = [
        skill for skill in required_skills
        if skill.strip().lower() in resume_set
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.strip().lower() not in resume_set
    ]

    if not required_skills:
        match_score = 0
    else:
        match_score = round(
            len(matched_skills) / len(required_skills) * 100
        )

    return match_score, matched_skills, missing_skills

