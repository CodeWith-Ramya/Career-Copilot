# -------------------------------
# Agentic AI Career Co-Pilot
# Integration Script
# -------------------------------

# Person 1 – Skill Extractor
from person1_skill_extractor.agent import extract_profile_data

# Person 2 – Gap Analyzer
from person2_gap_analyzer.main import analyze_skill_gap

# Person 4 – Roadmap Generator
from person4_roadmap_generator.agent import generate_learning_plan

import json
import sys

# -------------------------------
# 1. Resume Input (CLI)
# -------------------------------
print("Paste your resume text (Ctrl+Z then Enter on Windows, Ctrl+D on Mac/Linux):")
resume_text = sys.stdin.read()

profile = extract_profile_data(resume_text)

# -------------------------------
# 2. Select Target Role
# -------------------------------
ROLE_SKILL_MATRIX = {
    "Data Analyst": ["Python", "SQL", "Machine Learning", "Git"],
    "Frontend Developer": ["HTML", "CSS", "JavaScript", "React", "Git"],
    "Backend Developer": ["Python", "Django", "SQL", "APIs", "Git"]
}

print("\nAvailable roles:")
for role in ROLE_SKILL_MATRIX:
    print("-", role)

target_role = input("\nEnter your target role: ").strip()
role_skills = ROLE_SKILL_MATRIX.get(target_role, [])

# -------------------------------
# 3. Skill Gap Analysis
# -------------------------------
gap = analyze_skill_gap(profile["technical_skills"], role_skills)

# -------------------------------
# 4. Generate 30-Day Roadmap
# -------------------------------
roadmap = generate_learning_plan(
    gap_data={
        "missing_technical_skills": gap["missing_skills"],
        "missing_soft_skills": [],  # optional
        "missing_tools": [],        # optional
    },
    experience_level=profile["experience_level"],
    hours_per_week=10
)

# -------------------------------
# 5. Display Everything
# -------------------------------
print("\n----- Extracted Profile -----")
print(json.dumps(profile, indent=2))

print("\n----- Skill Gap Analysis -----")
print(json.dumps(gap, indent=2))

print("\n----- 30-Day Roadmap -----")
print(json.dumps(roadmap, indent=2))
