
def recommend_skills(missing_skills):

    learning_resources = {
        "Python": "Practice Python basics and projects.",
        "SQL": "Learn SQL queries, joins and subqueries.",
        "Machine Learning": "Study ML algorithms and model building.",
        "Deep Learning": "Learn neural networks and deep learning basics.",
        "NumPy": "Practice arrays and numerical operations.",
        "Pandas": "Learn data cleaning and data manipulation.",
        "Scikit-learn": "Practice ML models using Scikit-learn.",
        "Statistics": "Study probability and descriptive statistics.",
        "Data Analysis": "Practice analysing real-world datasets.",
        "Streamlit": "Build interactive Python web applications.",
        "Excel": "Practice formulas, charts and data analysis.",
        "Power BI": "Learn dashboards and data visualization."
    }

    recommendations = []

    for skill in missing_skills:
        recommendation = learning_resources.get(
            skill,
            "Explore beginner tutorials and build a small project."
        )

        recommendations.append({
            "skill": skill,
            "recommendation": recommendation
        })

    return recommendations
