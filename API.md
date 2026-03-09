# API Documentation

## Module Overview

The Resume Matching System consists of four main modules:

1. **text_processor.py** - Text cleaning and preprocessing
2. **skill_extractor.py** - Skill identification and analysis
3. **resume_matcher.py** - Main matching engine
4. **config.py** - Configuration and utilities

---

## TextProcessor API

### Class: TextProcessor

Handles text cleaning and keyword extraction.

#### Methods

##### `lowercase(text: str) -> str`
Convert text to lowercase.

**Parameters:**
- `text` (str): Input text

**Returns:**
- str: Lowercase text

**Example:**
```python
processor = TextProcessor()
result = processor.lowercase("Hello WORLD")  # "hello world"
```

---

##### `remove_punctuation(text: str) -> str`
Remove punctuation from text.

**Parameters:**
- `text` (str): Input text

**Returns:**
- str: Text without punctuation

**Example:**
```python
result = processor.remove_punctuation("Hello, world!")  # "Hello world"
```

---

##### `remove_extra_whitespace(text: str) -> str`
Remove extra whitespace.

**Parameters:**
- `text` (str): Input text

**Returns:**
- str: Text with normalized whitespace

**Example:**
```python
result = processor.remove_extra_whitespace("Hello    world")  # "Hello world"
```

---

##### `remove_stopwords(text: str) -> str`
Remove English stopwords.

**Parameters:**
- `text` (str): Input text

**Returns:**
- str: Text without stopwords

**Example:**
```python
result = processor.remove_stopwords("the quick brown fox")  # Removes "the"
```

---

##### `remove_urls(text: str) -> str`
Remove URLs from text.

**Parameters:**
- `text` (str): Input text

**Returns:**
- str: Text without URLs

**Example:**
```python
result = processor.remove_urls("Visit http://example.com for info")
```

---

##### `remove_emails(text: str) -> str`
Remove email addresses from text.

**Parameters:**
- `text` (str): Input text

**Returns:**
- str: Text without emails

**Example:**
```python
result = processor.remove_emails("Contact: john@example.com")
```

---

##### `clean_text(text: str) -> str`
Apply complete text cleaning pipeline.

**Parameters:**
- `text` (str): Raw text to clean

**Returns:**
- str: Cleaned text

**Pipeline:**
1. Remove URLs and emails
2. Convert to lowercase
3. Remove punctuation
4. Remove extra whitespace
5. Remove stopwords
6. Final whitespace cleanup

**Example:**
```python
raw = "VISIT http://example.com or email john@example.com!"
cleaned = processor.clean_text(raw)
```

---

##### `extract_keywords(text: str, num_keywords: int = 20) -> list`
Extract top keywords from text.

**Parameters:**
- `text` (str): Input text
- `num_keywords` (int): Number of keywords to extract (default: 20)

**Returns:**
- list: List of top keywords

**Example:**
```python
keywords = processor.extract_keywords(job_description, num_keywords=15)
# ['python', 'developer', 'experience', ...]
```

---

## SkillExtractor API

### Class: SkillExtractor

Identifies and analyzes skills from text.

#### Attributes

##### `COMMON_SKILLS`
Predefined set of 100+ common technical and professional skills including:
- Programming languages (Python, Java, JavaScript, etc.)
- Frameworks (Django, React, Spring, etc.)
- Databases (PostgreSQL, MongoDB, etc.)
- Cloud platforms (AWS, Azure, GCP, etc.)
- Soft skills (Leadership, Communication, etc.)

---

#### Methods

##### `extract_skills(text: str) -> set`
Extract skills from text.

**Parameters:**
- `text` (str): Input text

**Returns:**
- set: Set of identified skills

**Example:**
```python
extractor = SkillExtractor()
skills = extractor.extract_skills("I have experience with Python, Django, and AWS")
# {'python', 'django', 'aws'}
```

---

##### `find_missing_skills(resume_text: str, job_description_text: str) -> dict`
Identify skills required by job but missing from resume.

**Parameters:**
- `resume_text` (str): Resume content
- `job_description_text` (str): Job description content

**Returns:**
- dict: Analysis results with keys:
  - `resume_skills` (set): Skills found in resume
  - `job_skills` (set): Skills required by job
  - `missing_skills` (set): Skills in job but not resume
  - `matching_skills` (set): Skills in both
  - `match_count` (int): Number of matching skills
  - `total_required_skills` (int): Total skills required
  - `skill_match_percentage` (float): Match percentage (0-100)

**Example:**
```python
analysis = extractor.find_missing_skills(resume_text, job_text)

print(f"Matching: {analysis['matching_skills']}")
print(f"Missing: {analysis['missing_skills']}")
print(f"Match %: {analysis['skill_match_percentage']}")
```

---

## ResumeMatcher API

### Class: ResumeMatcher

Main matching engine using TF-IDF and cosine similarity.

#### Initialization

```python
matcher = ResumeMatcher()
```

---

#### Methods

##### `extract_text_from_pdf(pdf_path: str) -> str`
Extract text from PDF file.

**Parameters:**
- `pdf_path` (str): Path to PDF file

**Returns:**
- str: Extracted text

**Raises:**
- Prints error message on exception, returns empty string

**Example:**
```python
text = matcher.extract_text_from_pdf("resumes/document.pdf")
```

---

##### `read_text_file(file_path: str) -> str`
Read text from text file.

**Parameters:**
- `file_path` (str): Path to text file

**Returns:**
- str: File content

**Example:**
```python
text = matcher.read_text_file("jobs/job_desc.txt")
```

---

##### `calculate_similarity(resume_text: str, job_description_text: str) -> float`
Calculate cosine similarity between resume and job description.

**Parameters:**
- `resume_text` (str): Resume content
- `job_description_text` (str): Job description content

**Returns:**
- float: Similarity score (0.0-1.0)

**Algorithm:**
1. Clean both texts
2. Create TF-IDF vectors (unigrams + bigrams, max 500 features)
3. Calculate cosine similarity

**Example:**
```python
score = matcher.calculate_similarity(resume, job)
print(f"Similarity: {score:.4f}")  # e.g., 0.7245
```

---

##### `match_resume_to_job(resume_text: str, job_description_text: str, verbose: bool = True) -> dict`
Perform comprehensive matching between resume and job.

**Parameters:**
- `resume_text` (str): Resume content
- `job_description_text` (str): Job description content
- `verbose` (bool): Print detailed report (default: True)

**Returns:**
- dict: Comprehensive report with keys:
  - `similarity_score` (float): TF-IDF similarity (0-1)
  - `match_percentage` (float): Overall match (0-100)
  - `matching_skills` (list): Matching skills
  - `missing_skills` (list): Missing skills
  - `skill_match_count` (int): Count of matching skills
  - `total_required_skills` (int): Total skills required
  - `skill_match_percentage` (float): Skill match (0-100)
  - `resume_keywords` (list): Top keywords from resume
  - `job_keywords` (list): Top keywords from job
  - `recommendation` (str): Hiring recommendation

**Example:**
```python
report = matcher.match_resume_to_job(resume, job, verbose=True)
print(f"Match: {report['match_percentage']:.2f}%")
print(f"Missing: {report['missing_skills']}")
```

---

##### `match_resume_file_to_job_file(resume_path: str, job_path: str, verbose: bool = True) -> dict`
Match files (resume and job description).

**Parameters:**
- `resume_path` (str): Path to resume (.pdf or .txt)
- `job_path` (str): Path to job description (.txt)
- `verbose` (bool): Print detailed report (default: True)

**Returns:**
- dict: Matching report or error dict

**Example:**
```python
report = matcher.match_resume_file_to_job_file(
    "resumes/john_doe.pdf",
    "jobs/senior_dev.txt"
)
```

---

##### `batch_match(resume_paths: list, job_path: str, verbose: bool = False) -> pandas.DataFrame`
Match multiple resumes to single job.

**Parameters:**
- `resume_paths` (list): List of resume file paths
- `job_path` (str): Path to job description
- `verbose` (bool): Print details for each match (default: False)

**Returns:**
- pandas.DataFrame: Results sorted by match percentage (descending)

**Columns:**
- All columns from individual reports
- `resume_file`: Path to resume file

**Example:**
```python
resumes = ["resume1.txt", "resume2.pdf", "resume3.txt"]
results = matcher.batch_match(resumes, "job.txt")

# View top matches
print(results[['resume_file', 'match_percentage']].head())
```

---

## Config Module API

### Class: Config

Configuration settings for the system.

#### Attributes

```python
# Directory paths
Config.RESUMES_DIR = "resumes"
Config.JOBS_DIR = "jobs"

# TF-IDF parameters
Config.TFIDF_MAX_FEATURES = 500
Config.TFIDF_NGRAM_RANGE = (1, 2)
Config.TFIDF_MIN_DF = 1

# Similarity thresholds
Config.HIGH_MATCH_THRESHOLD = 80.0
Config.GOOD_MATCH_THRESHOLD = 60.0
Config.MODERATE_MATCH_THRESHOLD = 40.0

# Keyword extraction
Config.KEYWORDS_COUNT = 15

# Skill analysis
Config.HIGH_SKILL_MATCH_THRESHOLD = 80.0
Config.GOOD_SKILL_MATCH_THRESHOLD = 60.0
Config.MODERATE_SKILL_MATCH_THRESHOLD = 40.0
```

---

### Functions

##### `ensure_directories()`
Create required directories if they don't exist.

**Example:**
```python
from config import ensure_directories
ensure_directories()  # Creates resumes/ and jobs/ folders
```

---

##### `get_matching_quality(match_percentage: float) -> str`
Get quality rating based on match percentage.

**Returns:**
- str: "Excellent", "Good", "Moderate", or "Poor"

**Example:**
```python
quality = get_matching_quality(85.5)  # "Excellent"
```

---

##### `get_skill_match_quality(skill_match_percentage: float) -> str`
Get skill match quality rating.

**Returns:**
- str: "Excellent", "Good", "Moderate", or "Poor"

---

##### `format_report_for_export(report: dict, format_type: str = "dict") -> str | dict`
Format report for different export formats.

**Parameters:**
- `report` (dict): Matching report
- `format_type` (str): "dict", "json", or "csv"

**Returns:**
- str or dict: Formatted report

**Example:**
```python
json_report = format_report_for_export(report, "json")
```

---

##### `save_report_to_file(report: dict, filename: str)`
Save matching report to file.

**Parameters:**
- `report` (dict): Matching report
- `filename` (str): Output file (.txt, .json, or .csv)

**Example:**
```python
save_report_to_file(report, "results.json")
save_report_to_file(report, "results.csv")
```

---

##### `validate_files(resume_path: str, job_path: str) -> tuple`
Validate file existence and format.

**Returns:**
- tuple: (is_valid: bool, error_message: str | None)

**Example:**
```python
is_valid, error = validate_files("resume.pdf", "job.txt")
if not is_valid:
    print(f"Error: {error}")
```

---

## Examples

### Complete Workflow

```python
from resume_matcher import ResumeMatcher
from config import ensure_directories, save_report_to_file

# Ensure directories exist
ensure_directories()

# Initialize matcher
matcher = ResumeMatcher()

# Match resume to job
report = matcher.match_resume_file_to_job_file(
    "resumes/candidate.pdf",
    "jobs/position.txt"
)

# Save report
save_report_to_file(report, "results.json")

# Check results
print(f"Match: {report['match_percentage']:.2f}%")
print(f"Skills: {report['skill_match_percentage']:.2f}%")
```

### Batch Processing

```python
from resume_matcher import ResumeMatcher
import glob

matcher = ResumeMatcher()

# Find all resumes
resume_files = glob.glob("resumes/*.pdf") + glob.glob("resumes/*.txt")

# Match to job
results = matcher.batch_match(resume_files, "jobs/job.txt")

# Top 3 candidates
print(results[['resume_file', 'match_percentage']].head(3))
```

### Custom Analysis

```python
from skill_extractor import SkillExtractor
from text_processor import TextProcessor

extractor = SkillExtractor()
processor = TextProcessor()

# Extract skills
resume_skills = extractor.extract_skills(resume_text)
job_skills = extractor.extract_skills(job_text)

# Extract keywords
resume_keywords = processor.extract_keywords(resume_text, 10)
job_keywords = processor.extract_keywords(job_text, 10)

# Analyze skill gaps
missing = job_skills - resume_skills
common = job_skills & resume_skills

print(f"Match score: {len(common)}/{len(job_skills)}")
print(f"Missing: {missing}")
print(f"Common keywords: {set(resume_keywords) & set(job_keywords)}")
```

---

## Data Types

### Report Dictionary
```python
{
    'similarity_score': float,          # 0.0-1.0
    'match_percentage': float,          # 0.0-100.0
    'matching_skills': list,            # ['python', 'django', ...]
    'missing_skills': list,             # ['golang', 'rust', ...]
    'skill_match_count': int,           # Number of matching skills
    'total_required_skills': int,       # Total skills in job
    'skill_match_percentage': float,    # 0.0-100.0
    'resume_keywords': list,            # Top 15 keywords
    'job_keywords': list,               # Top 15 keywords
    'recommendation': str               # "Excellent match! ..."
}
```

---

## Error Handling

All methods include error handling:

```python
try:
    report = matcher.match_resume_file_to_job_file(resume, job)
    if 'error' in report:
        print(f"Error: {report['error']}")
    else:
        print(f"Match: {report['match_percentage']}%")
except Exception as e:
    print(f"Exception: {e}")
```

---

## Performance Considerations

- **TF-IDF Vectorization**: O(n*m) where n=vocab size, m=docs
- **Cosine Similarity**: O(n) where n=vocab size
- **Skill Extraction**: O(n) where n=text length
- **PDF Extraction**: 10-100ms per page depending on PDF complexity

### Optimization Tips

1. Reuse vectorizer for multiple comparisons
2. Use batch processing for multiple documents
3. Cache cleaned text for repeated analysis
4. Consider parallel processing for large batches

---

This API documentation provides comprehensive coverage of all available functions and classes.
