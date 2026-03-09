"""
Resume-Job Description Matching System using TF-IDF and Cosine Similarity.
"""

import PyPDF2
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from text_processor import TextProcessor
from skill_extractor import SkillExtractor


class ResumeMatcher:
    """Matches resumes against job descriptions using TF-IDF and cosine similarity."""
    
    def __init__(self):
        """Initialize the resume matcher."""
        self.text_processor = TextProcessor()
        self.skill_extractor = SkillExtractor()
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            lowercase=True,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=1
        )
        self.resume_skills = None
        self.job_skills = None
    
    def extract_text_from_pdf(self, pdf_path):
        """
        Extract text from a PDF file.
        
        Args:
            pdf_path (str): Path to the PDF file
            
        Returns:
            str: Extracted text from the PDF
        """
        text = ""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            print(f"Error reading PDF {pdf_path}: {str(e)}")
        
        return text
    
    def read_text_file(self, file_path):
        """
        Read text from a text file.
        
        Args:
            file_path (str): Path to the text file
            
        Returns:
            str: Content of the text file
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"Error reading file {file_path}: {str(e)}")
            return ""
    
    def calculate_similarity(self, resume_text, job_description_text):
        """
        Calculate cosine similarity between resume and job description.
        
        Args:
            resume_text (str): Resume content
            job_description_text (str): Job description content
            
        Returns:
            float: Similarity score between 0 and 1
        """
        # Clean texts
        cleaned_resume = self.text_processor.clean_text(resume_text)
        cleaned_job_desc = self.text_processor.clean_text(job_description_text)
        
        # Vectorize texts using TF-IDF
        try:
            tfidf_matrix = self.vectorizer.fit_transform([cleaned_resume, cleaned_job_desc])
            
            # Calculate cosine similarity
            similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            return float(similarity_score)
        except Exception as e:
            print(f"Error calculating similarity: {str(e)}")
            return 0.0
    
    def match_resume_to_job(self, resume_text, job_description_text, verbose=True):
        """
        Perform comprehensive matching between resume and job description.
        
        Args:
            resume_text (str): Resume content
            job_description_text (str): Job description content
            verbose (bool): Whether to print details
            
        Returns:
            dict: Comprehensive matching report
        """
        # Calculate similarity score
        similarity_score = self.calculate_similarity(resume_text, job_description_text)
        match_percentage = min(similarity_score * 100, 100)
        
        # Extract skills and find missing ones
        skills_analysis = self.skill_extractor.find_missing_skills(
            resume_text, 
            job_description_text
        )
        
        # Extract keywords from both texts
        resume_keywords = self.text_processor.extract_keywords(resume_text, num_keywords=15)
        job_keywords = self.text_processor.extract_keywords(job_description_text, num_keywords=15)
        
        # Prepare report
        report = {
            'similarity_score': round(similarity_score, 4),
            'match_percentage': round(match_percentage, 2),
            'matching_skills': list(skills_analysis['matching_skills']),
            'missing_skills': list(skills_analysis['missing_skills']),
            'skill_match_count': skills_analysis['match_count'],
            'total_required_skills': skills_analysis['total_required_skills'],
            'skill_match_percentage': round(skills_analysis['skill_match_percentage'], 2),
            'resume_keywords': resume_keywords,
            'job_keywords': job_keywords,
            'recommendation': self._get_recommendation(match_percentage, skills_analysis['skill_match_percentage'])
        }
        
        if verbose:
            self._print_report(report)
        
        return report
    
    def match_resume_file_to_job_file(self, resume_path, job_path, verbose=True):
        """
        Match a resume file to a job description file.
        
        Args:
            resume_path (str): Path to resume (PDF or TXT)
            job_path (str): Path to job description (TXT)
            verbose (bool): Whether to print details
            
        Returns:
            dict: Comprehensive matching report
        """
        # Extract resume text
        if resume_path.lower().endswith('.pdf'):
            resume_text = self.extract_text_from_pdf(resume_path)
        else:
            resume_text = self.read_text_file(resume_path)
        
        # Extract job description text
        job_text = self.read_text_file(job_path)
        
        if not resume_text or not job_text:
            return {
                'error': 'Failed to read one or both files',
                'resume_path': resume_path,
                'job_path': job_path
            }
        
        return self.match_resume_to_job(resume_text, job_text, verbose=verbose)
    
    @staticmethod
    def _get_recommendation(match_percentage, skill_match_percentage):
        """
        Generate a recommendation based on match scores.
        
        Args:
            match_percentage (float): Overall match percentage
            skill_match_percentage (float): Skill match percentage
            
        Returns:
            str: Recommendation text
        """
        avg_score = (match_percentage + skill_match_percentage) / 2
        
        if avg_score >= 80:
            return "Excellent match! Strong candidate for the position."
        elif avg_score >= 60:
            return "Good match! Candidate has most required qualifications."
        elif avg_score >= 40:
            return "Moderate match. Candidate may need some additional skills."
        else:
            return "Poor match. Candidate significant skill gaps for this position."
    
    @staticmethod
    def _print_report(report):
        """Print matching report in a formatted way."""
        if 'error' in report:
            print(f"Error: {report['error']}")
            return
        
        print("\n" + "="*60)
        print("RESUME-JOB DESCRIPTION MATCHING REPORT")
        print("="*60)
        
        print(f"\nOverall Match Score: {report['match_percentage']:.2f}%")
        print(f"Similarity Score: {report['similarity_score']:.4f}")
        
        print(f"\nSkill Analysis:")
        print(f"  - Matching Skills: {report['skill_match_count']}/{report['total_required_skills']}")
        print(f"  - Skill Match Percentage: {report['skill_match_percentage']:.2f}%")
        
        if report['matching_skills']:
            print(f"\nMatching Skills ({len(report['matching_skills'])}):")
            for skill in sorted(report['matching_skills']):
                print(f"  ✓ {skill}")
        
        if report['missing_skills']:
            print(f"\nMissing Skills ({len(report['missing_skills'])}):")
            for skill in sorted(report['missing_skills']):
                print(f"  ✗ {skill}")
        
        print(f"\nTop Resume Keywords:")
        print(f"  {', '.join(report['resume_keywords'])}")
        
        print(f"\nTop Job Description Keywords:")
        print(f"  {', '.join(report['job_keywords'])}")
        
        print(f"\nRecommendation: {report['recommendation']}")
        print("="*60 + "\n")
    
    def batch_match(self, resume_paths, job_path, verbose=False):
        """
        Match multiple resumes to a single job description.
        
        Args:
            resume_paths (list): List of resume file paths
            job_path (str): Path to job description
            verbose (bool): Whether to print details
            
        Returns:
            pandas.DataFrame: DataFrame with matching results
        """
        results = []
        
        for resume_path in resume_paths:
            report = self.match_resume_file_to_job_file(resume_path, job_path, verbose=verbose)
            report['resume_file'] = resume_path
            results.append(report)
        
        # Sort by match percentage
        results_sorted = sorted(results, key=lambda x: x.get('match_percentage', 0), reverse=True)
        
        return pd.DataFrame(results_sorted)
