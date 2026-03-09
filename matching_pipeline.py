"""
Step-by-step pipeline demonstrating resume → job description matching.

This script follows the nine steps described in the user request:

1. load a resume PDF file (or text file)
2. load a job description text file
3. extract text from the resume (using our PDF helper)
4. preprocess both texts (cleaning, lowercasing, etc.)
5. convert them into TF‑IDF vectors
6. compute cosine similarity score
7. extract skills from both texts
8. identify missing skills
9. print the match score and missing skills

It uses the helper modules already present in the workspace, but does
not rely on the high‑level ``ResumeMatcher`` class so that each step is
explicitly shown.

Usage::

    python matching_pipeline.py resumes/my_resume.pdf jobs/my_job.txt

If the resume is a plain text file you may supply ``.txt`` instead of
``.pdf``; the extraction step will simply read the file.
"""

import sys
import os
from pdf_extractor import extract_text_from_pdf
from text_preprocessing import preprocess_text
from tfidf_vectorization import resume_job_tfidf, cosine_similarity_percentage
from simple_skill_extractor import compare_skills


def run_pipeline(resume_path: str, job_path: str):
    # 1. load resume / 2. load job description
    if not os.path.exists(resume_path):
        raise FileNotFoundError(f"Resume file not found: {resume_path}")
    if not os.path.exists(job_path):
        raise FileNotFoundError(f"Job description file not found: {job_path}")

    # 3. extract text from resume
    if resume_path.lower().endswith(".pdf"):
        resume_text = extract_text_from_pdf(resume_path)
    else:
        with open(resume_path, "r", encoding="utf-8") as f:
            resume_text = f.read()

    # always read job as text
    with open(job_path, "r", encoding="utf-8") as f:
        job_text = f.read()

    # 4. preprocess both texts
    resume_clean = preprocess_text(resume_text)
    job_clean = preprocess_text(job_text)

    # 5.+6. TF-IDF + similarity
    tfidf_result = resume_job_tfidf(resume_clean, job_clean)
    raw_score = tfidf_result["similarity"]
    percent_score = cosine_similarity_percentage(
        tfidf_result["resume_vector"], tfidf_result["job_vector"]
    )

    # 7.+8. extract and compare skills
    skill_report = compare_skills(resume_clean, job_clean)
    missing_skills = skill_report["missing_skills"]

    # 9. print results
    print("\n=== MATCH REPORT ===")
    print(f"Resume file: {resume_path}")
    print(f"Job file:    {job_path}\n")
    print(f"Cosine similarity: {raw_score:.4f} ({percent_score:.2f}%)")
    print(f"Skills found in resume: {skill_report['resume_skills']}" )
    print(f"Skills required by job: {skill_report['job_skills']}" )
    print(f"Missing skills: {missing_skills}" )

    # return everything for programmatic use
    return {
        "tfidf": tfidf_result,
        "skills": skill_report,
    }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python matching_pipeline.py <resume.pdf/txt> <job.txt>")
        sys.exit(1)

    resume_file = sys.argv[1]
    job_file = sys.argv[2]

    run_pipeline(resume_file, job_file)
