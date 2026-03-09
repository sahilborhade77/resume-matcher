"""
A minimal skill extraction system using a small predefined list of technical skills.

The module exposes two functions:

* `extract_skills(text)` – finds any of the skills present in the input string.
* `compare_skills(resume_text, job_text)` – returns resume skills, job skills,
  and the set of missing skills (required by the job but absent from the resume).

This is intended as a lightweight example; the more comprehensive
`SkillExtractor` class in `skill_extractor.py` offers a larger skill list and
additional utilities, but this simple version satisfies the basic"requirements
from the user prompt.
"""

from typing import Set, Dict
import re

# predefined list of common tech skills (lowercase)
COMMON_SKILLS = {
    "python",
    "machine learning",
    "sql",
    "data analysis",
    "nlp",
    "tensorflow",
    "pandas",
    "numpy",
}


def extract_skills(text: str) -> Set[str]:
    """Return a set of skills found in the given text.

    Args:
        text: input string (resume, job description, etc.)
    Returns:
        set of skill names (lowercase) from ``COMMON_SKILLS`` that appear in the
        text. Matching is case‑insensitive and ignores punctuation.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")

    normalized = text.lower()
    # remove common punctuation to avoid false negatives
    normalized = re.sub(r"[^a-z0-9\s]", " ", normalized)

    found = set()
    for skill in COMMON_SKILLS:
        # match whole word or phrase boundaries
        # use simple substring search since skills are short
        if skill in normalized:
            found.add(skill)
    return found


def compare_skills(resume_text: str, job_description_text: str) -> Dict[str, Set[str]]:
    """Compare resume and job description for missing skills.

    Args:
        resume_text: text of the candidate's resume
        job_description_text: text of the job listing

    Returns:
        dict with keys:
            - "resume_skills": skills extracted from resume
            - "job_skills": skills extracted from job description
            - "missing_skills": skills required by job but absent in resume
    """
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description_text)
    missing = job_skills - resume_skills
    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing,
    }


# demo when run directly
if __name__ == "__main__":
    resume = "Experienced Python developer proficient with Pandas and NumPy."
    job = (
        "We require a Python engineer with machine learning background, "
        "familiarity with TensorFlow, Pandas, and SQL."
    )

    print("Resume text:", resume)
    print("Job text:", job)

    comparison = compare_skills(resume, job)
    print("\nExtracted resume skills:", comparison["resume_skills"])
    print("Extracted job skills:", comparison["job_skills"])
    print("Missing skills:", comparison["missing_skills"])
