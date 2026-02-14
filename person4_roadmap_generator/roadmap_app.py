from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from agent import generate_learning_plan

app = FastAPI(
    title="30-Day Roadmap Generator"
)

class GapAnalysis(BaseModel):
    missing_technical_skills: List[str]
    missing_soft_skills: List[str]
    missing_tools: List[str]

@app.post("/generate_roadmap")
def create_roadmap(data: GapAnalysis):

    experience_level = "beginner"
    hours_per_week = 10

    plan = generate_learning_plan(
        gap_data=data.dict(),
        experience_level=experience_level,
        hours_per_week=hours_per_week
    )

    return plan
