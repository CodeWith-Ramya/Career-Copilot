import re

TECHNICAL_SKILLS = [
    "Python", "Java", "SQL",
    "Machine Learning",
    "Data Structures",
    "Web Development"
]

SOFT_SKILLS = [
    "Communication",
    "Teamwork",
    "Leadership",
    "Problem Solving",
    "Critical Thinking"
]

def extract_profile_data(raw_text: str) -> dict:
    text = raw_text.lower()

    technical_skills = set()
    soft_skills = set()

    for skill in TECHNICAL_SKILLS:
        if skill.lower() in text:
            technical_skills.add(skill)

    for skill in SOFT_SKILLS:
        if skill.lower() in text:
            soft_skills.add(skill)

    # Experience estimation (deterministic)
    experience_level = "Beginner"

    if re.search(r"\b(1|2)\s+years\b", text):
        experience_level = "Intermediate"
    elif re.search(r"\b(3|4|5)\+?\s+years\b", text):
        experience_level = "Advanced"

    senior_keywords = ["lead", "designed", "architected"]
    if any(word in text for word in senior_keywords):
        experience_level = "Advanced"

    return {
        "technical_skills": sorted(list(technical_skills)),
        "soft_skills": sorted(list(soft_skills)),
        "experience_level": experience_level
    }
