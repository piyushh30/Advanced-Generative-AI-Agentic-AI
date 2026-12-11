"""A transparent, deterministic placement-assistant teaching demo.

The example uses simple keyword matching to illustrate task decomposition,
tool-like functions, observations, and a final roadmap. It is not an LLM agent
and must not be used to make hiring decisions.
"""
SKILL_LIBRARY = {
    "python": ["Python basics", "functions and data structures", "file handling"],
    "sql": ["SELECT, WHERE and JOIN", "GROUP BY and aggregation", "query practice"],
    "machine learning": ["supervised learning", "model evaluation", "feature engineering"],
    "communication": ["STAR method", "project explanation", "mock interview"],
    "data analysis": ["data cleaning", "exploratory analysis", "visualization"],
    "java": ["OOP fundamentals", "collections", "exception handling"],
}

def extract_skills(job_description: str) -> list[str]:
    text = job_description.lower()
    return [skill for skill in SKILL_LIBRARY if skill in text]

def build_roadmap(skills: list[str]) -> list[str]:
    if not skills:
        return ["Review the job description and manually identify its required skills."]
    roadmap = []
    for skill in skills:
        roadmap.extend([f"{skill.title()}: {step}" for step in SKILL_LIBRARY[skill]])
    return roadmap

def run_assistant(job_description: str) -> dict:
    # Observe: accept the job description.
    # Plan: identify skill categories and sequence preparation tasks.
    skills = extract_skills(job_description)
    # Act: call local helper functions as safe, read-only tools.
    roadmap = build_roadmap(skills)
    # Observe: return evidence and limitations for the user to inspect.
    return {
        "identified_skills": skills,
        "preparation_roadmap": roadmap,
        "limitations": "Keyword matching can miss synonyms and context. Verify against the full job description."
    }

if __name__ == "__main__":
    jd = input("Paste a sample job description: ")
    result = run_assistant(jd)
    print("\nIdentified skills:")
    for skill in result["identified_skills"]:
        print("-", skill)
    print("\nPreparation roadmap:")
    for day, task in enumerate(result["preparation_roadmap"], start=1):
        print(f"{day}. {task}")
    print("\nNote:", result["limitations"])
