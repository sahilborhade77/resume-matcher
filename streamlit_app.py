import streamlit as st
from tempfile import NamedTemporaryFile
import os
import nltk

from pdf_extractor import extract_text_from_pdf
from text_preprocessing import preprocess_text
from tfidf_vectorization import resume_job_tfidf, cosine_similarity_percentage
from simple_skill_extractor import compare_skills

# Ensure NLTK resources are available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


def get_text_from_uploaded_file(uploaded_file):
    """Extract text string from an uploaded resume or job description file."""
    if uploaded_file is None:
        return ""

    fname = uploaded_file.name.lower()
    if fname.endswith(".pdf"):
        # save to temporary file then extract
        with NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name
        try:
            text = extract_text_from_pdf(tmp_path)
        finally:
            os.unlink(tmp_path)
        return text
    else:
        # assume it's plain text
        return uploaded_file.read().decode("utf-8")


def main():
    st.title("📄 Resume–Job Description Matcher")
    st.write("Upload a resume and provide a job description to see how well they match.")

    st.sidebar.header("Inputs")
    resume_file = st.sidebar.file_uploader("Upload resume (PDF or text)", type=["pdf", "txt"])
    job_file = st.sidebar.file_uploader("Upload job description (text)", type=["txt"])

    job_text_area = st.sidebar.text_area("Or paste job description text")

    if st.sidebar.button("Compute Match"):
        # gather inputs
        resume_text = get_text_from_uploaded_file(resume_file)
        if job_file:
            job_text = get_text_from_uploaded_file(job_file)
        else:
            job_text = job_text_area

        if not resume_text:
            st.error("Please upload a resume file.")
            return
        if not job_text:
            st.error("Please provide a job description (upload or paste).")
            return

        # preprocess
        resume_clean = preprocess_text(resume_text)
        job_clean = preprocess_text(job_text)

        # compute tfidf and similarity
        tfidf_result = resume_job_tfidf(resume_clean, job_clean)
        score_pct = cosine_similarity_percentage(tfidf_result['resume_vector'], tfidf_result['job_vector'])

        # skills
        skill_report = compare_skills(resume_clean, job_clean)
        missing = skill_report['missing_skills']

        # display
        st.subheader("Results")
        st.metric("Similarity", f"{score_pct:.2f}%")

        st.write("### Skills from resume")
        st.write(skill_report['resume_skills'])
        st.write("### Skills required by job")
        st.write(skill_report['job_skills'])
        st.write("### Missing skills")
        if missing:
            st.write(missing)
        else:
            st.success("None – resume covers all required skills!")

        # show top keywords maybe
        st.write("---")
        st.write("*This application uses TF-IDF vectorization and cosine similarity.*")


if __name__ == "__main__":
    main()
