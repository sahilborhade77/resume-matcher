# Resume-Job Description Matching System

A comprehensive Python-based system that matches resumes against job descriptions using NLP techniques including TF-IDF vectorization, cosine similarity, and skill extraction.

## Features

- **PDF and Text File Support**: Read resumes in PDF or text format and job descriptions in text format
- **Text Preprocessing**: Automatic cleaning including lowercase conversion, punctuation removal, and stopword elimination
- **TF-IDF Vectorization**: Convert text into weighted term vectors for comparison
- **Cosine Similarity**: Calculate numerical similarity between resume and job description (0-1 scale)
- **Match Percentage**: Display overall match quality as a percentage
- **Skill Analysis**: 
  - Extract technical and professional skills from both documents
  - Identify matching skills
  - List missing skills needed for the position
  - Calculate skill match percentage
- **Keyword Extraction**: Identify top keywords from resume and job description
- **Batch Processing**: Match multiple resumes to a job and rank them by compatibility
- **Comprehensive Reporting**: Detailed analysis with recommendations

## System Architecture

### Modules

1. **text_processor.py**
   - `TextProcessor` class for text cleaning and preprocessing
   - Functions: lowercase, remove punctuation, remove stopwords, remove URLs/emails
   - Keyword extraction capabilities

2. **skill_extractor.py**
   - `SkillExtractor` class for identifying skills
   - Comprehensive skill database (100+ common skills)
   - Functions to extract and compare skills between documents
   - Identifies missing skills

3. **resume_matcher.py**
   - `ResumeMatcher` class - main matching engine
   - PDF text extraction using PyPDF2
   - TF-IDF vectorization using scikit-learn
   - Cosine similarity calculation
   - Batch processing capabilities
   - Comprehensive reporting

4. **main.py**
   - Main script with demo functionality
   - Sample data generation
   - Single and batch matching examples

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. Clone or download the project:
```bash
cd resume-matcher
```

2. Create a virtual environment (recommended):
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start

1. **Run the demo**:
```bash
python main.py
```

This will create sample resume and job description files, then demonstrate matching.

### Adding Your Own Data

1. **Add Resumes**:
   - Place resume files in the `resumes/` folder
   - Supported formats: `.txt` or `.pdf`

2. **Add Job Descriptions**:
   - Place job description text files in the `jobs/` folder
   - Format: `.txt` files only

3. **Run the matcher**:
```bash
python main.py
```

### Programmatic Usage

```python
from resume_matcher import ResumeMatcher

# Initialize matcher
matcher = ResumeMatcher()

# Match files
report = matcher.match_resume_file_to_job_file(
    "resumes/my_resume.pdf",
    "jobs/job_description.txt"
)

# Or match text directly
resume_text = "..."
job_text = "..."
report = matcher.match_resume_to_job(resume_text, job_text)

# Batch processing
report = matcher.batch_match(
    ["resumes/resume1.txt", "resumes/resume2.txt"],
    "jobs/job.txt"
)
print(report)  # Returns pandas DataFrame
```

## Output

### Matching Report Includes

- **Similarity Score**: 0-1 scale, calculated using TF-IDF and cosine similarity
- **Match Percentage**: 0-100%, overall match quality
- **Matching Skills**: Skills found in both resume and job description
- **Missing Skills**: Skills required by job but not in resume
- **Skill Match Count**: Number of matching skills vs. total required
- **Skill Match Percentage**: Percentage of required skills present
- **Top Keywords**: Most important terms from both documents
- **Recommendation**: Hiring recommendation based on overall scores

### Example Output

```
============================================================
RESUME-JOB DESCRIPTION MATCHING REPORT
============================================================

Overall Match Score: 82.45%
Similarity Score: 0.8245

Skill Analysis:
  - Matching Skills: 12/16
  - Skill Match Percentage: 75.00%

Matching Skills (12):
  ✓ python
  ✓ javascript
  ✓ react
  ... (more skills)

Missing Skills (4):
  ✗ golang
  ✗ kubernetes
  ... (more skills)

Top Resume Keywords:
  python, javascript, web, development, ...

Top Job Description Keywords:
  python, senior, developer, experience, ...

Recommendation: Good match! Candidate has most required qualifications.
============================================================
```

## Dependencies

- **scikit-learn**: Machine learning library for TF-IDF vectorization and cosine similarity
- **nltk**: Natural Language Toolkit for tokenization and stopword removal
- **PyPDF2**: PDF file handling and text extraction
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing

## Algorithm Details

### Text Preprocessing Pipeline
1. Remove URLs and email addresses
2. Convert to lowercase
3. Remove punctuation
4. Remove extra whitespace
5. Remove English stopwords
6. Final whitespace cleanup

### Similarity Calculation
1. Clean both texts
2. Create TF-IDF vectors using unigrams and bigrams
3. Calculate cosine similarity between vectors
4. Scale to 0-100 percentage

### Skill Matching
1. Extract skills using predefined skill database
2. Identify skills in resume
3. Identify skills in job description
4. Calculate intersection and difference
5. Compute skill match percentage

## Classes and Methods

### TextProcessor
```python
text_processor = TextProcessor()
text_processor.clean_text(text)              # Full cleaning pipeline
text_processor.extract_keywords(text)        # Top keywords extraction
```

### SkillExtractor
```python
extractor = SkillExtractor()
skills = extractor.extract_skills(text)      # Extract skills from text
analysis = extractor.find_missing_skills(resume, job)  # Skill comparison
```

### ResumeMatcher
```python
matcher = ResumeMatcher()

# Single matching
report = matcher.match_resume_to_job(resume_text, job_text)
report = matcher.match_resume_file_to_job_file(resume_path, job_path)

# Batch processing
df = matcher.batch_match(resume_paths, job_path)

# File I/O
text = matcher.extract_text_from_pdf(pdf_path)
text = matcher.read_text_file(txt_path)
```

## Customization

### Adding Custom Skills

Edit `skill_extractor.py` and add skills to the `COMMON_SKILLS` set:

```python
COMMON_SKILLS = {
    # ... existing skills ...
    'my_custom_skill',
    'another_skill',
}
```

### Adjusting TF-IDF Parameters

Modify `ResumeMatcher.__init__()`:

```python
self.vectorizer = TfidfVectorizer(
    max_features=500,          # Increase for more terms
    ngram_range=(1, 2),         # Change to (1, 3) for trigrams
    min_df=1,                   # Adjust minimum document frequency
)
```

### Recommendation Thresholds

Modify `_get_recommendation()` method to adjust scoring thresholds.

## Limitations

- Skill extraction works best with clearly named skills
- Resume formatting impacts text extraction quality
- PDF extraction may vary depending on PDF structure
- Large text documents may take longer to process
- Similarity scores are based on content overlap; subjective qualifications may not be captured

## Future Enhancements

- Advanced NLP with BERT or similar models
- Resume parsing for structured data extraction
- Integration with job portals (LinkedIn, Indeed)
- Machine learning model trained on successful matches
- GUI/Web interface
- Multi-language support
- Resume formatting analysis
- Experience level matching
- Location and salary matching

## Troubleshooting

### "PDF file is empty or corrupted"
- Ensure the PDF file is valid and readable
- Try extracting text manually to verify content

### "No skills found in resume/job"
- Check that text was extracted correctly
- Add custom skills to the skill database

### "Low match percentage despite similar jobs"
- Text preprocessing may remove important context
- Job description may use different terminology than resume
- Adjust TF-IDF parameters for your specific use case

## License

This project is provided as-is for educational and commercial use.

## Contributing

Feel free to extend this system with:
- Additional preprocessing techniques
- New skill databases
- Machine learning models
- Improved similarity metrics
- Additional features

## Support

For issues or questions, refer to the module docstrings and inline comments.
