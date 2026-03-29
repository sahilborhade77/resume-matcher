# 📄 Resume–Job Description Matching System

An AI-powered tool that analyzes how well a resume matches a job description using NLP and TF-IDF similarity scoring.

![Python](https://img.shields.io/badge/Python-3.10-blue?style=flat&logo=python)
![NLP](https://img.shields.io/badge/NLP-TF--IDF-purple?style=flat)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red?style=flat&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat)

---

## 📌 Overview

This system helps job seekers understand **how well their resume matches a job description** before applying. It extracts text from resumes, generates TF-IDF embeddings, and computes a similarity score — also highlighting missing skills and keyword gaps.

---

## ✨ Features

- **Resume text extraction** — Parses PDF and DOCX resumes automatically
- **TF-IDF similarity scoring** — Measures semantic overlap between resume and JD
- **Skill gap analysis** — Identifies skills present in JD but missing from resume
- **Keyword highlighting** — Shows matched and missing keywords visually
- **Match percentage** — Clean percentage score for quick assessment
- **Streamlit UI** — Simple web interface for uploading and analyzing

---

## 🛠 Tech Stack

| Component | Technology |
|---|---|
| NLP / Embeddings | TF-IDF (Scikit-learn) |
| Text Extraction | PyPDF2, python-docx |
| Preprocessing | NLTK (tokenization, stopword removal) |
| Similarity | Cosine Similarity |
| UI | Streamlit |
| Language | Python 3.10 |

---

## 🧠 How It Works

```
Resume (PDF/DOCX) + Job Description (text)
    │
    ▼
[Text Extraction] Parse resume content
    │
    ▼
[Preprocessing] Tokenize, remove stopwords, lemmatize
    │
    ▼
[TF-IDF Vectorization] Generate document embeddings
    │
    ▼
[Cosine Similarity] Compute match score
    │
    ▼
[Output] Match %, matched keywords, missing skills
```

---

## 📁 Project Structure

```
resume-matcher/
├── data/
│   └── sample_resumes/          # Sample resume files
├── modules/
│   ├── extractor.py             # PDF/DOCX text extraction
│   ├── preprocessor.py          # NLP preprocessing
│   ├── vectorizer.py            # TF-IDF vectorization
│   └── matcher.py               # Cosine similarity scoring
├── app.py                       # Streamlit dashboard
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Installation

```bash
git clone https://github.com/sahilborhade77/resume-matcher.git
cd resume-matcher
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Sample Output

```
Match Score     : 74.3%
Matched Skills  : Python, Machine Learning, Data Analysis, SQL
Missing Skills  : Docker, Kubernetes, AWS
```

---


## 👤 Author

**Sahil Borhade** — [LinkedIn](https://www.linkedin.com/in/sahil-borhade-ai/) • [GitHub](https://github.com/sahilborhade77)
