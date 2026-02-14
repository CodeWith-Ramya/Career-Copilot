from agent import generate_learning_plan

if __name__ == "__main__":

    dummy_gap = {
        "missing_technical_skills": ["Python", "SQL"],
        "missing_soft_skills": ["Communication"],
        "missing_tools": ["Git"]
    }

    plan = generate_learning_plan(
        gap_data=dummy_gap,
        experience_level="beginner",
        hours_per_week=10
    )

    print(plan)
