# Project Structure Documentation

## Directory Layout

```
resume-matcher/
├── README.md                    # Main documentation
├── QUICKSTART.md               # Quick start guide
├── API.md                      # Comprehensive API documentation
├── USE_CASES.md                # Real-world use cases
├── STRUCTURE.md                # This file
├── requirements.txt            # Python dependencies
├── 
├── resumes/                    # Resume files storage
│   └── sample_resume.txt       # Sample resume for testing
│
├── jobs/                       # Job description files storage
│   └── sample_job.txt          # Sample job description for testing
│
├── main.py                     # Main entry point with demo
├── examples.py                 # Advanced examples
├── test_system.py              # Unit tests
│
├── text_processor.py           # Text cleaning module
├── skill_extractor.py          # Skill extraction module
├── resume_matcher.py           # Main matching engine
└── config.py                   # Configuration and utilities
```

---

## File Descriptions

### Core Modules

#### `text_processor.py` (240 lines)
**Purpose:** Text preprocessing and cleaning

**Key Classes:**
- `TextProcessor`: Main text processing class

**Key Methods:**
- `clean_text()`: Full cleaning pipeline
- `extract_keywords()`: Keyword extraction
- `remove_urls()`, `remove_emails()`, `remove_punctuation()`, etc.

**Dependencies:** nltk, string, re

---

#### `skill_extractor.py` (180 lines)
**Purpose:** Skill identification and analysis

**Key Classes:**
- `SkillExtractor`: Skill extraction and analysis
- `COMMON_SKILLS`: Database of 100+ skills

**Key Methods:**
- `extract_skills()`: Extract skills from text
- `find_missing_skills()`: Identify missing skills

**Dependencies:** nltk, text_processor

---

#### `resume_matcher.py` (320 lines)
**Purpose:** Main matching engine using TF-IDF and cosine similarity

**Key Classes:**
- `ResumeMatcher`: Main matching class

**Key Methods:**
- `calculate_similarity()`: TF-IDF cosine similarity
- `match_resume_to_job()`: Complete matching workflow
- `batch_match()`: Multiple resume matching
- `extract_text_from_pdf()`: PDF text extraction

**Dependencies:** PyPDF2, sklearn, numpy, pandas, text_processor, skill_extractor

---

## Statistics

| File | Lines | Classes | Methods |
|------|-------|---------|---------|
| text_processor.py | 240 | 1 | 9 |
| skill_extractor.py | 180 | 1 | 2 |
| resume_matcher.py | 320 | 1 | 9 |
| config.py | 180 | 1 | 6 |
| main.py | 150 | 0 | 2 |
| examples.py | 350 | 0 | 6 |
| test_system.py | 250 | 4 | 15+ |
| **Total** | **1,670** | **8** | **50+** |

---

## Key Features Implemented

✓ PDF text extraction
✓ Text cleaning and preprocessing  
✓ TF-IDF vectorization
✓ Cosine similarity calculation
✓ Skill extraction (100+ skills)
✓ Missing skill identification
✓ Keyword extraction
✓ Batch processing
✓ Comprehensive reporting
✓ File validation
✓ Multiple export formats
✓ Unit and integration tests
