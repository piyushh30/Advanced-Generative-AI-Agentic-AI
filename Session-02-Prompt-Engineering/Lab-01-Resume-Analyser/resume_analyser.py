"""Rule-based resume analyser starter for prompt-engineering exercises.

Students can replace the extraction logic with an LLM call later. The sample
resume is fictional. Do not commit real personal resumes to this public repo.
"""
import re
import json

SKILLS = ["python", "sql", "excel", "machine learning", "communication",
          "pandas", "data analysis", "power bi", "java", "project management"]

def analyse_resume(resume_text: str) -> dict:
    text = resume_text.lower()
    found = [skill for skill in SKILLS if skill in text]
    years = re.findall(r"(\d+)\+?\s+years?", text)
    suggestions = []
    if not found:
        suggestions.append("Add a clearly labelled skills section.")
    if not re.search(r"\b( built | improved | increased | reduced | led )", " " + text):
        suggestions.append("Add achievement statements with measurable outcomes.")
    if not re.search(r"\b20\d{2}\b", text):
        suggestions.append("Include dates for education and work experience.")
    if not suggestions:
        suggestions.append("Tailor the skills and achievements to each target role.")
    return {
        "skills_found": found,
        "experience_years_mentions": years,
        "improvement_suggestions": suggestions,
        "note": "This is a simple keyword demo, not a hiring or eligibility decision."
    }

if __name__ == "__main__":
    sample = """Alex Student
    Python, SQL, pandas, data analysis and communication.
    Built a dashboard that reduced weekly reporting time by 30%.
    Data intern, 1 year. 2025."""
    print(json.dumps(analyse_resume(sample), indent=2))
