# Quick Start Guide

## Installation (5 minutes)

### Step 1: Clone or Download
```bash
cd resume-matcher
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## Running the System

### Option 1: Run Demo (Recommended for First Time)
```bash
python main.py
```

This will:
- Create sample resume and job description files
- Demonstrate single matching
- Demonstrate batch processing
- Show matching results

**Expected Output:**
```
============================================================
RESUME-JOB DESCRIPTION MATCHING REPORT
============================================================

Overall Match Score: 82.45%
Similarity Score: 0.8245

Skill Analysis:
  - Matching Skills: 12/16
  - Skill Match Percentage: 75.00%

[... more details ...]

Recommendation: Good match! Candidate has most required qualifications.
============================================================
```

### Option 2: Run Advanced Examples
```bash
python examples.py
```

This will run 6 different examples:
1. Single resume to job matching
2. Text preprocessing demonstration
3. Skill extraction analysis
4. Batch processing multiple resumes
5. Similarity score explanation
6. Keyword extraction

### Option 3: Run Tests
```bash
python test_system.py
```

This will run unit and integration tests to verify the system works correctly.

## Using Your Own Files

### Step 1: Add Resumes
Place your resume files in the `resumes/` folder:
- Format: `.txt` or `.pdf`
- Example: `resumes/my_resume.pdf`

### Step 2: Add Job Descriptions
Place job description files in the `jobs/` folder:
- Format: `.txt` only
- Example: `jobs/senior_developer.txt`

### Step 3: Run Main Script
```bash
python main.py
```

The system will automatically:
- Find all resumes and job descriptions
- Match each resume to each job
- Display results ranked by match percentage

## Python Code Examples

### Example 1: Simple Matching
```python
from resume_matcher import ResumeMatcher

matcher = ResumeMatcher()

resume_text = "I have 5 years Python and Django experience"
job_text = "We need Python Django developer with 5+ years"

report = matcher.match_resume_to_job(resume_text, job_text)
print(f"Match: {report['match_percentage']:.2f}%")
```

### Example 2: File-based Matching
```python
from resume_matcher import ResumeMatcher

matcher = ResumeMatcher()

report = matcher.match_resume_file_to_job_file(
    "resumes/john_resume.pdf",
    "jobs/senior_developer.txt"
)

print(f"Matching skills: {report['matching_skills']}")
print(f"Missing skills: {report['missing_skills']}")
```

### Example 3: Batch Matching
```python
from resume_matcher import ResumeMatcher

matcher = ResumeMatcher()

resumes = [
    "resumes/resume1.txt",
    "resumes/resume2.txt",
    "resumes/resume3.txt"
]

results = matcher.batch_match(resumes, "jobs/job.txt")

# Display top matches
print(results[['resume_file', 'match_percentage']].head())
```

### Example 4: Extract Skills
```python
from skill_extractor import SkillExtractor

extractor = SkillExtractor()

resume_text = "Expert in Python, Django, PostgreSQL, React"
job_text = "Looking for Python, Java, Docker, Kubernetes"

analysis = extractor.find_missing_skills(resume_text, job_text)

print(f"Matching: {analysis['matching_skills']}")
print(f"Missing: {analysis['missing_skills']}")
print(f"Match %: {analysis['skill_match_percentage']:.1f}%")
```

### Example 5: Clean Text
```python
from text_processor import TextProcessor

processor = TextProcessor()

raw_text = "I'm a Senior Python Developer @ TechCorp (http://techcorp.com). Email: john@example.com"
cleaned = processor.clean_text(raw_text)

print(cleaned)
# Output: senior python developer techcorp email
```

## Understanding Scores

### Match Percentage (0-100%)
- **80-100%**: Excellent match - Strong candidate
- **60-80%**: Good match - Most qualifications met
- **40-60%**: Moderate match - Some gaps exist
- **0-40%**: Poor match - Significant gaps

### Similarity Score (0.0-1.0)
- **0.80+**: Excellent similarity
- **0.60-0.80**: Good similarity
- **0.40-0.60**: Moderate similarity
- **0.00-0.40**: Poor similarity

### Skill Match Percentage
- Percentage of job-required skills found in resume
- Higher percentage = better candidate match
- Shows specific skills missing for the role

## Troubleshooting

### "No module named 'sklearn'"
```bash
pip install scikit-learn
```

### "No module named 'nltk'"
```bash
pip install nltk
```

### "PDF file error"
- Ensure PDF is not corrupted
- Try converting to text file format
- Check file permissions

### "No files found"
- Ensure files are in correct directories
- Check file extensions (`.txt` or `.pdf`)
- Verify folders exist

### "Low match percentage"
- Review job description carefully
- Ensure resume uses similar terminology
- Check if critical skills are mentioned
- Consider adjusting skill database

## Next Steps

1. **Customize Skills Database**
   - Edit `skill_extractor.py`
   - Add your specific skills to `COMMON_SKILLS`

2. **Adjust Parameters**
   - Modify `config.py` for thresholds
   - Adjust TF-IDF settings in `resume_matcher.py`

3. **Add Features**
   - Integrate with APIs (LinkedIn, Indeed)
   - Add PDF generation for reports
   - Create web interface with Flask
   - Add machine learning-based matching

4. **Integrate in Your Workflow**
   - Use as library in other projects
   - Build batch processing pipelines
   - Create automated job matching service

## Performance Tips

- **Single vs Batch**: Batch processing is more efficient for multiple files
- **Large Files**: Text cleaning takes longer on large documents
- **PDF Extraction**: PDFs take longer than text files to process
- **Parallel Processing**: Consider using multiprocessing for many resumes

## Support

For issues, check:
- README.md for detailed documentation
- examples.py for usage patterns
- test_system.py for expected behavior
- Inline code comments for implementation details

Happy matching! 🎯
