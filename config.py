"""
Configuration and utility functions for the Resume Matching System.
"""

import os


class Config:
    """Configuration settings for the matching system."""
    
    # Directory paths
    RESUMES_DIR = "resumes"
    JOBS_DIR = "jobs"
    
    # TF-IDF parameters
    TFIDF_MAX_FEATURES = 500
    TFIDF_NGRAM_RANGE = (1, 2)
    TFIDF_MIN_DF = 1
    
    # Similarity thresholds
    HIGH_MATCH_THRESHOLD = 80.0      # Excellent match
    GOOD_MATCH_THRESHOLD = 60.0      # Good match
    MODERATE_MATCH_THRESHOLD = 40.0  # Moderate match
    
    # Keyword extraction
    KEYWORDS_COUNT = 15
    
    # Skill analysis
    HIGH_SKILL_MATCH_THRESHOLD = 80.0
    GOOD_SKILL_MATCH_THRESHOLD = 60.0
    MODERATE_SKILL_MATCH_THRESHOLD = 40.0


def ensure_directories():
    """Ensure required directories exist."""
    os.makedirs(Config.RESUMES_DIR, exist_ok=True)
    os.makedirs(Config.JOBS_DIR, exist_ok=True)


def get_matching_quality(match_percentage):
    """
    Get quality rating based on match percentage.
    
    Args:
        match_percentage (float): Match percentage (0-100)
        
    Returns:
        str: Quality rating
    """
    if match_percentage >= Config.HIGH_MATCH_THRESHOLD:
        return "Excellent"
    elif match_percentage >= Config.GOOD_MATCH_THRESHOLD:
        return "Good"
    elif match_percentage >= Config.MODERATE_MATCH_THRESHOLD:
        return "Moderate"
    else:
        return "Poor"


def get_skill_match_quality(skill_match_percentage):
    """
    Get skill match quality rating.
    
    Args:
        skill_match_percentage (float): Skill match percentage (0-100)
        
    Returns:
        str: Quality rating
    """
    if skill_match_percentage >= Config.HIGH_SKILL_MATCH_THRESHOLD:
        return "Excellent"
    elif skill_match_percentage >= Config.GOOD_SKILL_MATCH_THRESHOLD:
        return "Good"
    elif skill_match_percentage >= Config.MODERATE_SKILL_MATCH_THRESHOLD:
        return "Moderate"
    else:
        return "Poor"


def format_report_for_export(report, format_type="dict"):
    """
    Format report for export to different formats.
    
    Args:
        report (dict): Matching report
        format_type (str): Format type (dict, json, csv)
        
    Returns:
        str or dict: Formatted report
    """
    if format_type == "json":
        import json
        # Convert sets to lists for JSON serialization
        report_json = report.copy()
        report_json['matching_skills'] = list(report_json['matching_skills'])
        report_json['missing_skills'] = list(report_json['missing_skills'])
        return json.dumps(report_json, indent=2)
    
    elif format_type == "csv":
        return f"Match Percentage,Skill Match %,Matching Skills Count,Total Skills Required\n" \
               f"{report['match_percentage']},{report['skill_match_percentage']},{report['skill_match_count']},{report['total_required_skills']}"
    
    else:  # dict format
        return report


def save_report_to_file(report, filename):
    """
    Save matching report to a file.
    
    Args:
        report (dict): Matching report
        filename (str): Output filename (with extension)
    """
    if filename.endswith('.json'):
        import json
        report_copy = report.copy()
        report_copy['matching_skills'] = list(report_copy['matching_skills'])
        report_copy['missing_skills'] = list(report_copy['missing_skills'])
        with open(filename, 'w') as f:
            json.dump(report_copy, f, indent=2)
    
    elif filename.endswith('.txt'):
        with open(filename, 'w') as f:
            f.write("RESUME-JOB MATCHING REPORT\n")
            f.write("="*60 + "\n\n")
            f.write(f"Overall Match Score: {report['match_percentage']:.2f}%\n")
            f.write(f"Similarity Score: {report['similarity_score']:.4f}\n")
            f.write(f"Skill Match: {report['skill_match_percentage']:.2f}%\n")
            f.write(f"Matching Skills: {report['skill_match_count']}/{report['total_required_skills']}\n")
            f.write(f"\nMatching Skills:\n")
            for skill in sorted(report['matching_skills']):
                f.write(f"  - {skill}\n")
            f.write(f"\nMissing Skills:\n")
            for skill in sorted(report['missing_skills']):
                f.write(f"  - {skill}\n")
            f.write(f"\nRecommendation: {report['recommendation']}\n")
    
    elif filename.endswith('.csv'):
        import csv
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Metric', 'Value'])
            writer.writerow(['Match Percentage', report['match_percentage']])
            writer.writerow(['Similarity Score', report['similarity_score']])
            writer.writerow(['Skill Match Percentage', report['skill_match_percentage']])
            writer.writerow(['Matching Skills Count', report['skill_match_count']])
            writer.writerow(['Total Required Skills', report['total_required_skills']])
            writer.writerow(['Recommendation', report['recommendation']])


def validate_files(resume_path, job_path):
    """
    Validate that required files exist.
    
    Args:
        resume_path (str): Path to resume file
        job_path (str): Path to job description file
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not os.path.exists(resume_path):
        return False, f"Resume file not found: {resume_path}"
    
    if not os.path.exists(job_path):
        return False, f"Job description file not found: {job_path}"
    
    if not resume_path.lower().endswith(('.pdf', '.txt')):
        return False, f"Resume must be PDF or TXT file: {resume_path}"
    
    if not job_path.lower().endswith('.txt'):
        return False, f"Job description must be TXT file: {job_path}"
    
    return True, None
