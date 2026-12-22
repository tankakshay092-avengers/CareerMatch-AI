
import re


def generate_resume_suggestions(
    resume_text,
    resume_skills,
    missing_skills
):
    suggestions = []

    text = resume_text.lower()

    # 1. Missing Skills Analysis
    if missing_skills:
        suggestions.append({
            "category": "Job-Specific Skills",
            "priority": "High",
            "suggestion": (
                "The job description requires these skills: "
                + ", ".join(missing_skills)
                + ". Learn and demonstrate relevant skills through practical projects."
            )
        })

    # 2. Project Analysis
    project_keywords = [
        "project", "projects", "academic project",
        "personal project"
    ]

    has_projects = any(word in text for word in project_keywords)

    if not has_projects:
        suggestions.append({
            "category": "Project Experience",
            "priority": "High",
            "suggestion": (
                "Add relevant academic or personal projects. "
                "Mention the project objective, technologies used "
                "and your contribution."
            )
        })
    else:
        project_details = [
            "technologies", "developed", "implemented",
            "contribution", "built"
        ]

        if not any(word in text for word in project_details):
            suggestions.append({
                "category": "Project Description",
                "priority": "Medium",
                "suggestion": (
                    "Improve your project descriptions by explaining "
                    "what you built, which technologies you used "
                    "and what your contribution was."
                )
            })

    # 3. Internship / Experience Analysis
    experience_headings = [
        "work experience",
        "professional experience",
        "internship experience",
        "employment history"
    ]

    has_experience_section = any(
        heading in text for heading in experience_headings
    )

    if not has_experience_section:
        suggestions.append({
            "category": "Experience Section",
            "priority": "Medium",
            "suggestion": (
                "If you have completed any internships, training "
                "or practical work, add a clearly labelled "
                "Experience section. Do not add experience you do not have."
            )
        })

    # 4. ATS Keyword Analysis
    if missing_skills:
        suggestions.append({
            "category": "ATS Keywords",
            "priority": "High",
            "suggestion": (
                "Where accurate, include relevant job-description "
                "keywords such as "
                + ", ".join(missing_skills)
                + " in your skills or project sections."
            )
        })

    # 5. Education Section
    education_keywords = [
        "education", "qualification", "bachelor",
        "university", "college"
    ]

    if not any(word in text for word in education_keywords):
        suggestions.append({
            "category": "Education Details",
            "priority": "Medium",
            "suggestion": (
                "Add your degree, college name and expected graduation year."
            )
        })

    # 6. Skills Section
    if not resume_skills:
        suggestions.append({
            "category": "Technical Skills",
            "priority": "High",
            "suggestion": (
                "Add a clearly labelled Technical Skills section "
                "containing your relevant skills."
            )
        })

    # 7. Resume Length
    word_count = len(resume_text.split())

    if word_count < 150:
        suggestions.append({
            "category": "Resume Content",
            "priority": "Medium",
            "suggestion": (
                "Your resume contains limited text. Add relevant "
                "education, project details and achievements where applicable."
            )
        })

    if not suggestions:
        suggestions.append({
            "category": "Overall Resume",
            "priority": "Low",
            "suggestion": (
                "No major issues were detected by the current "
                "rule-based checks. Review your resume for accuracy "
                "and relevance to each job."
            )
        })

    return suggestions
