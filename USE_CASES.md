# Practical Use Cases & Implementation Guide

This document provides real-world scenarios and implementation patterns for the Resume Matching System.

## Use Case 1: Recruiting Agency Filter

**Scenario:** A recruiting agency receives 100+ resumes for a job posting and needs to quickly filter to top 10 candidates.

### Implementation

```python
import os
from resume_matcher import ResumeMatcher
import pandas as pd

def filter_resumes_for_position(job_file, top_n=10):
    """Filter and rank resumes for a position."""
    
    matcher = ResumeMatcher()
    resumes_dir = "resumes"
    
    # Get all resumes
    resume_files = [
        os.path.join(resumes_dir, f) 
        for f in os.listdir(resumes_dir) 
        if f.endswith(('.pdf', '.txt'))
    ]
    
    # Match all resumes to job
    results = matcher.batch_match(resume_files, job_file)
    
    # Get top candidates
    top_candidates = results.nlargest(top_n, 'match_percentage')
    
    # Export results
    top_candidates.to_csv("top_candidates.csv", index=False)
    
    return top_candidates

# Usage
top_10 = filter_resumes_for_position("jobs/senior_developer.txt", top_n=10)
print(top_10[['resume_file', 'match_percentage', 'recommendation']])
```

---

## Use Case 2: Job Seeker Resume Optimization

**Scenario:** A job seeker wants to optimize their resume for a specific position by identifying missing skills and keywords.

### Implementation

```python
from resume_matcher import ResumeMatcher
from skill_extractor import SkillExtractor
from text_processor import TextProcessor

def analyze_resume_for_job(resume_file, job_file):
    """Analyze resume and provide optimization suggestions."""
    
    matcher = ResumeMatcher()
    extractor = SkillExtractor()
    processor = TextProcessor()
    
    # Read files
    resume_text = matcher.read_text_file(resume_file)
    job_text = matcher.read_text_file(job_file)
    
    # Get matching report
    report = matcher.match_resume_to_job(resume_text, job_text, verbose=False)
    
    # Get skill analysis
    skill_analysis = extractor.find_missing_skills(resume_text, job_text)
    
    # Get keywords
    resume_keywords = processor.extract_keywords(resume_text)
    job_keywords = processor.extract_keywords(job_text)
    
    print("RESUME OPTIMIZATION SUGGESTIONS")
    print("="*60)
    print(f"\nCurrent Match: {report['match_percentage']:.2f}%")
    print(f"Skill Coverage: {skill_analysis['skill_match_percentage']:.1f}%")
    
    print(f"\n✓ Matching Skills ({len(skill_analysis['matching_skills'])}):")
    for skill in sorted(skill_analysis['matching_skills'])[:5]:
        print(f"  - {skill}")
    
    print(f"\n✗ Missing Skills ({len(skill_analysis['missing_skills'])}):")
    print("  Add these skills to improve match:")
    for skill in sorted(skill_analysis['missing_skills'])[:5]:
        print(f"  - {skill}")
    
    print(f"\n📝 Keywords to Add:")
    missing_keywords = set(job_keywords) - set(resume_keywords)
    for keyword in list(missing_keywords)[:5]:
        print(f"  - {keyword}")
    
    return report

# Usage
analyze_resume_for_job("resumes/my_resume.txt", "jobs/job.txt")
```

---

## Use Case 3: Automated Job Portal Integration

**Scenario:** Integrate with a job portal API to automatically match stored resumes to new job postings.

### Implementation

```python
from resume_matcher import ResumeMatcher
from config import Config
import json
from datetime import datetime

class JobPortalMatcher:
    """Integration with job portal for automated matching."""
    
    def __init__(self):
        self.matcher = ResumeMatcher()
        self.match_threshold = 0.6
        self.results_log = []
    
    def process_new_job_posting(self, job_data):
        """Process new job and match against stored resumes."""
        
        # Save job to file
        job_id = job_data['id']
        job_file = f"jobs/job_{job_id}.txt"
        with open(job_file, 'w') as f:
            f.write(f"Title: {job_data['title']}\n")
            f.write(f"Description: {job_data['description']}\n")
            f.write(f"Requirements: {job_data['requirements']}\n")
        
        # Get all candidate resumes
        import os
        resumes = [
            os.path.join(Config.RESUMES_DIR, f)
            for f in os.listdir(Config.RESUMES_DIR)
            if f.endswith(('.pdf', '.txt'))
        ]
        
        if not resumes:
            return []
        
        # Match resumes to job
        results = self.matcher.batch_match(resumes, job_file)
        
        # Filter above threshold
        qualified = results[results['match_percentage'] >= self.match_threshold * 100]
        
        # Log results
        self._log_matching(job_id, qualified)
        
        return qualified
    
    def _log_matching(self, job_id, results):
        """Log matching results."""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'job_id': job_id,
            'matches_found': len(results),
            'top_candidate_score': results['match_percentage'].max() if len(results) > 0 else 0
        }
        self.results_log.append(log_entry)
        
        with open("matching_log.json", 'w') as f:
            json.dump(self.results_log, f, indent=2)

# Usage
porter = JobPortalMatcher()
new_job = {
    'id': 'JOB001',
    'title': 'Senior Python Developer',
    'description': 'We need an experienced Python developer...',
    'requirements': 'Python, Django, PostgreSQL, Docker, AWS...'
}
matches = porter.process_new_job_posting(new_job)
print(f"Found {len(matches)} qualified candidates")
```

---

## Use Case 4: HR Analytics Dashboard

**Scenario:** HR department wants analytics on candidate pools and job requirements matching.

### Implementation

```python
import pandas as pd
from resume_matcher import ResumeMatcher
import os

class HRAnalytics:
    """HR Analytics for resume and job matching."""
    
    def __init__(self):
        self.matcher = ResumeMatcher()
    
    def generate_analytics_report(self, jobs_dir="jobs", resumes_dir="resumes"):
        """Generate comprehensive analytics report."""
        
        # Get all jobs and resumes
        jobs = [f for f in os.listdir(jobs_dir) if f.endswith('.txt')]
        resumes = [f for f in os.listdir(resumes_dir) if f.endswith(('.txt', '.pdf'))]
        
        analytics = {
            'total_resumes': len(resumes),
            'total_jobs': len(jobs),
            'matching_matrix': [],
            'job_stats': [],
            'resume_stats': []
        }
        
        # Analyze each job
        for job in jobs:
            job_path = os.path.join(jobs_dir, job)
            resume_paths = [os.path.join(resumes_dir, r) for r in resumes]
            
            results = self.matcher.batch_match(resume_paths, job_path, verbose=False)
            
            analytics['matching_matrix'].append({
                'job': job,
                'avg_match': results['match_percentage'].mean(),
                'max_match': results['match_percentage'].max(),
                'min_match': results['match_percentage'].min(),
                'qualified_count': len(results[results['match_percentage'] >= 60]),
                'avg_skills_match': results['skill_match_percentage'].mean()
            })
        
        return self._generate_report_html(analytics)
    
    def _generate_report_html(self, analytics):
        """Generate HTML report."""
        
        html = f"""
        <html>
        <head><title>HR Matching Analytics</title></head>
        <body>
        <h1>Resume-Job Matching Analytics</h1>
        
        <h2>Summary</h2>
        <p>Total Resumes: {analytics['total_resumes']}</p>
        <p>Total Jobs: {analytics['total_jobs']}</p>
        
        <h2>Job Analysis</h2>
        <table border="1">
        <tr><th>Job</th><th>Avg Match</th><th>Max Match</th><th>Qualified</th></tr>
        """
        
        for job_stat in analytics['matching_matrix']:
            html += f"""
            <tr>
            <td>{job_stat['job']}</td>
            <td>{job_stat['avg_match']:.1f}%</td>
            <td>{job_stat['max_match']:.1f}%</td>
            <td>{job_stat['qualified_count']}</td>
            </tr>
            """
        
        html += """
        </table>
        </body>
        </html>
        """
        
        with open("analytics_report.html", 'w') as f:
            f.write(html)
        
        return html

# Usage
analytics = HRAnalytics()
analytics.generate_analytics_report()
```

---

## Use Case 5: Skill Gap Analysis

**Scenario:** Company wants to understand skill gaps in their candidate pool for a specific role.

### Implementation

```python
from skill_extractor import SkillExtractor
from resume_matcher import ResumeMatcher
from collections import Counter
import os

class SkillGapAnalyzer:
    """Analyze skill gaps in candidate pool."""
    
    def __init__(self):
        self.extractor = SkillExtractor()
        self.matcher = ResumeMatcher()
    
    def analyze_skill_gaps(self, job_file, resumes_dir="resumes"):
        """Analyze collective skill gaps."""
        
        # Read job requirements
        job_text = self.matcher.read_text_file(job_file)
        required_skills = self.extractor.extract_skills(job_text)
        
        # Analyze all resumes
        all_missing_skills = Counter()
        all_matching_skills = Counter()
        total_candidates = 0
        
        for resume_file in os.listdir(resumes_dir):
            if not resume_file.endswith(('.txt', '.pdf')):
                continue
            
            resume_path = os.path.join(resumes_dir, resume_file)
            resume_text = self.matcher.read_text_file(resume_path)
            
            analysis = self.extractor.find_missing_skills(resume_text, job_text)
            
            for skill in analysis['missing_skills']:
                all_missing_skills[skill] += 1
            
            for skill in analysis['matching_skills']:
                all_matching_skills[skill] += 1
            
            total_candidates += 1
        
        # Generate report
        return self._generate_gap_report(
            required_skills, 
            all_missing_skills, 
            all_matching_skills, 
            total_candidates
        )
    
    def _generate_gap_report(self, required, missing, matching, total):
        """Generate skill gap report."""
        
        print("SKILL GAP ANALYSIS REPORT")
        print("="*60)
        print(f"Total Candidates Analyzed: {total}\n")
        
        print("Most Common Missing Skills:")
        for skill, count in missing.most_common(10):
            percentage = (count / total) * 100
            print(f"  {skill:20} - Missing in {count}/{total} ({percentage:.1f}%)")
        
        print("\nMost Common Matching Skills:")
        for skill, count in matching.most_common(10):
            percentage = (count / total) * 100
            print(f"  {skill:20} - Present in {count}/{total} ({percentage:.1f}%)")
        
        print("\nRecommendations:")
        print("  1. Consider training programs for missing skills")
        print("  2. Adjust job requirements if skills are rare")
        print("  3. Prioritize candidates with matching core skills")

# Usage
analyzer = SkillGapAnalyzer()
analyzer.analyze_skill_gaps("jobs/senior_developer.txt")
```

---

## Use Case 6: Resume Database Search

**Scenario:** Search resume database for candidates matching specific criteria.

### Implementation

```python
import os
from resume_matcher import ResumeMatcher
import pandas as pd

class ResumeDatabase:
    """Search and query resume database."""
    
    def __init__(self, resumes_dir="resumes"):
        self.matcher = ResumeMatcher()
        self.resumes_dir = resumes_dir
        self.cache = {}
    
    def search_by_skills(self, skills, min_match=0.7):
        """Search for candidates with specific skills."""
        
        # Create temporary job file with required skills
        job_content = f"Required skills: {', '.join(skills)}"
        temp_job = "temp_search.txt"
        with open(temp_job, 'w') as f:
            f.write(job_content)
        
        # Get all resumes
        resumes = [
            os.path.join(self.resumes_dir, f)
            for f in os.listdir(self.resumes_dir)
            if f.endswith(('.txt', '.pdf'))
        ]
        
        # Match all
        results = self.matcher.batch_match(resumes, temp_job)
        
        # Filter by threshold
        candidates = results[results['skill_match_percentage'] >= min_match * 100]
        
        # Cleanup
        os.remove(temp_job)
        
        return candidates.sort_values('skill_match_percentage', ascending=False)
    
    def search_by_keywords(self, keywords, min_match=0.5):
        """Search for resumes containing specific keywords."""
        
        # Create temporary job with keywords
        job_content = f"Keywords: {', '.join(keywords)}"
        temp_job = "temp_keyword_search.txt"
        with open(temp_job, 'w') as f:
            f.write(job_content)
        
        # Get all resumes
        resumes = [
            os.path.join(self.resumes_dir, f)
            for f in os.listdir(self.resumes_dir)
            if f.endswith(('.txt', '.pdf'))
        ]
        
        # Match and filter
        results = self.matcher.batch_match(resumes, temp_job, verbose=False)
        candidates = results[results['match_percentage'] >= min_match * 100]
        
        # Cleanup
        os.remove(temp_job)
        
        return candidates.sort_values('match_percentage', ascending=False)

# Usage
db = ResumeDatabase()

# Search for Python developers
python_devs = db.search_by_skills(['python', 'django', 'postgresql'])
print(python_devs[['resume_file', 'skill_match_percentage']])

# Search by keywords
keywords = ['machine learning', 'data analysis']
ml_candidates = db.search_by_keywords(keywords)
print(ml_candidates[['resume_file', 'match_percentage']])
```

---

## Use Case 7: Competitive Job Analysis

**Scenario:** Analyze multiple job descriptions to understand competitive requirements in a market.

### Implementation

```python
from text_processor import TextProcessor
from skill_extractor import SkillExtractor
import os

class CompetitiveJobAnalysis:
    """Analyze and compare job requirements across market."""
    
    def __init__(self):
        self.processor = TextProcessor()
        self.extractor = SkillExtractor()
    
    def analyze_market_requirements(self, jobs_dir="jobs"):
        """Analyze common requirements across all jobs."""
        
        all_skills = {}
        all_keywords = {}
        total_jobs = 0
        
        for job_file in os.listdir(jobs_dir):
            if not job_file.endswith('.txt'):
                continue
            
            job_path = os.path.join(jobs_dir, job_file)
            with open(job_path, 'r') as f:
                job_text = f.read()
            
            # Extract skills
            skills = self.extractor.extract_skills(job_text)
            for skill in skills:
                all_skills[skill] = all_skills.get(skill, 0) + 1
            
            # Extract keywords
            keywords = self.processor.extract_keywords(job_text, 20)
            for keyword in keywords:
                all_keywords[keyword] = all_keywords.get(keyword, 0) + 1
            
            total_jobs += 1
        
        # Print analysis
        print("COMPETITIVE JOB MARKET ANALYSIS")
        print("="*60)
        print(f"Jobs Analyzed: {total_jobs}\n")
        
        print("Most In-Demand Skills:")
        sorted_skills = sorted(all_skills.items(), key=lambda x: x[1], reverse=True)
        for skill, count in sorted_skills[:15]:
            percentage = (count / total_jobs) * 100
            print(f"  {skill:20} - {percentage:5.1f}% ({count} jobs)")
        
        print("\nMost Common Keywords:")
        sorted_keywords = sorted(all_keywords.items(), key=lambda x: x[1], reverse=True)
        for keyword, count in sorted_keywords[:15]:
            percentage = (count / total_jobs) * 100
            print(f"  {keyword:20} - {percentage:5.1f}% ({count} jobs)")

# Usage
analysis = CompetitiveJobAnalysis()
analysis.analyze_market_requirements()
```

---

## Implementation Best Practices

### 1. Error Handling
```python
from config import validate_files

resume_path = "resume.pdf"
job_path = "job.txt"

is_valid, error = validate_files(resume_path, job_path)
if not is_valid:
    print(f"Validation Error: {error}")
```

### 2. Caching Results
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_resume_text(file_path):
    with open(file_path, 'r') as f:
        return f.read()
```

### 3. Logging
```python
import logging

logging.basicConfig(filename='matching.log', level=logging.INFO)
logging.info(f"Matched {resume_path} against {job_path}")
```

### 4. Parallel Processing
```python
from concurrent.futures import ProcessPoolExecutor

def process_file(resume_path):
    matcher = ResumeMatcher()
    return matcher.extract_text_from_pdf(resume_path)

with ProcessPoolExecutor(max_workers=4) as executor:
    results = executor.map(process_file, resume_paths)
```

---

These use cases demonstrate the flexibility and power of the Resume Matching System in various real-world applications.
