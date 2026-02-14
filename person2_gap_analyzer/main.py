from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Skill Gap Analyzer")


# -------- Input Schema --------
class GapRequest(BaseModel):
    user_skills: List[str]
    role_skills: List[str]


# -------- Core Logic Function (KEEP NAME STABLE) --------
def analyze_skill_gap(user_skills: list, role_skills: list) -> dict:
    user_set = set(skill.lower() for skill in user_skills)
    role_set = set(skill.lower() for skill in role_skills)

    matched = user_set.intersection(role_set)
    missing = role_set - user_set

    if len(role_set) == 0:
        readiness = 0.0
    else:
        readiness = round((len(matched) / len(role_set)) * 100, 2)

    return {
        "readiness_score": readiness,
        "missing_skills": sorted(list(missing))
    }


# -------- API Endpoint --------
@app.post("/analyze_gap")
def analyze_gap(request: GapRequest):
    return analyze_skill_gap(request.user_skills, request.role_skills)
