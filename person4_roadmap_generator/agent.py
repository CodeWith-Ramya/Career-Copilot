# agent.py

def generate_learning_plan(gap_data: dict, experience_level: str, hours_per_week: int) -> dict:

    # Extract skills
    technical = gap_data.get("missing_technical_skills", [])
    soft = gap_data.get("missing_soft_skills", [])
    tools = gap_data.get("missing_tools", [])

    # Determine intensity
    if hours_per_week < 5:
        intensity = "low"
    elif hours_per_week <= 10:
        intensity = "medium"
    else:
        intensity = "high"

    # Experience adjustment
    if experience_level.lower() == "beginner":
        capstone_type = "Guided capstone project"
    elif experience_level.lower() == "intermediate":
        capstone_type = "Independent project with milestones"
    else:
        capstone_type = "Advanced real-world project"

    # Week allocation logic
    week_1 = {
        "focus": technical[:1],
        "mini_project": "Basic exercises and tutorials",
        "hours_expected": hours_per_week
    }

    week_2 = {
        "focus": technical[1:2],
        "mini_project": "Build small application using learned skills",
        "hours_expected": hours_per_week
    }

    week_3 = {
        "focus": soft + tools,
        "mini_project": "Apply tools in structured mini project",
        "hours_expected": hours_per_week
    }

    week_4 = {
        "focus": ["Revision"],
        "mini_project": capstone_type,
        "hours_expected": hours_per_week
    }

    evaluation_metrics = [
        "Completion of weekly mini-projects",
        "Demonstration of capstone project",
        "Self-assessment review",
        "Peer or mentor feedback"
    ]

    return {
        "week_1": week_1,
        "week_2": week_2,
        "week_3": week_3,
        "week_4": week_4,
        "evaluation_metrics": evaluation_metrics
    }
