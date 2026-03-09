"""
Skill extraction module for identifying missing skills.
"""

from nltk.tokenize import word_tokenize
from text_processor import TextProcessor


class SkillExtractor:
    """Extracts and identifies skills from text."""
    
    # Common technical and professional skills
    COMMON_SKILLS = {
        # Programming Languages
        'python', 'java', 'javascript', 'typescript', 'cpp', 'c++', 'c#', 'csharp',
        'php', 'ruby', 'golang', 'go', 'rust', 'kotlin', 'swift', 'scala', 'r',
        'matlab', 'perl', 'groovy', 'dart', 'elixir', 'haskell', 'clojure',
        
        # Web Technologies
        'html', 'css', 'react', 'angular', 'vue', 'node', 'nodejs', 'express',
        'django', 'flask', 'spring', 'dotnet', '.net', 'asp.net', 'rails', 'laravel',
        'fastapi', 'graphql', 'rest', 'api', 'ajax', 'jquery',
        
        # Databases
        'sql', 'mysql', 'postgresql', 'mongodb', 'cassandra', 'redis', 'elasticsearch',
        'oracle', 'sqlite', 'dynamodb', 'firebase', 'couchdb', 'neo4j',
        
        # Data Science & ML
        'machine learning', 'ml', 'deep learning', 'tensorflow', 'pytorch',
        'sklearn', 'scikit-learn', 'pandas', 'numpy', 'scipy', 'matplotlib',
        'seaborn', 'keras', 'nlp', 'computer vision', 'cv', 'data science',
        'statistics', 'statistical analysis', 'tableau', 'power bi', 'powerbi',
        
        # Cloud & DevOps
        'aws', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes', 'k8s',
        'jenkins', 'gitlab', 'github', 'git', 'ci cd', 'devops', 'terraform',
        'ansible', 'cloudformation', 'lambda', 'ec2',
        
        # Big Data
        'spark', 'hadoop', 'hive', 'pig', 'mapreduce', 'kafka', 'airflow',
        'etl', 'data pipeline', 'snowflake', 'bigquery', 'redshift',
        
        # Tools & Platforms
        'git', 'github', 'gitlab', 'bitbucket', 'jira', 'confluence', 'slack',
        'linux', 'windows', 'unix', 'macos', 'docker', 'jenkins', 'sonarqube',
        'postman', 'swagger', 'junit', 'pytest', 'selenium', 'appium',
        
        # Soft Skills
        'communication', 'teamwork', 'problem solving', 'problem-solving',
        'leadership', 'project management', 'agile', 'scrum', 'kanban',
        'analytical', 'critical thinking', 'time management', 'collaboration',
        'adaptability', 'creativity', 'attention to detail',
        
        # Other Common Skills
        'api development', 'microservices', 'design patterns', 'oop', 'solid',
        'functional programming', 'concurrency', 'security', 'encryption',
        'authentication', 'authorization', 'testing', 'unit testing',
        'integration testing', 'performance optimization', 'scalability',
        'documentation', 'technical writing', 'code review',
    }
    
    def __init__(self):
        """Initialize the skill extractor."""
        self.text_processor = TextProcessor()
    
    def extract_skills(self, text):
        """
        Extract skills from text.
        
        Args:
            text (str): Text to extract skills from
            
        Returns:
            set: Set of identified skills
        """
        # Clean text but keep it relatively intact for skill matching
        text_lower = text.lower()
        
        # Extract words
        words = word_tokenize(text_lower)
        
        # Find matching skills
        identified_skills = set()
        
        # Check for direct word matches
        for word in words:
            if word in self.COMMON_SKILLS:
                identified_skills.add(word)
        
        # Check for multi-word skills
        text_words = ' '.join(words)
        for skill in self.COMMON_SKILLS:
            if skill in text_words and ' ' in skill:
                identified_skills.add(skill)
        
        return identified_skills
    
    def find_missing_skills(self, resume_text, job_description_text):
        """
        Identify skills required by the job that are missing from the resume.
        
        Args:
            resume_text (str): Resume content
            job_description_text (str): Job description content
            
        Returns:
            dict: Dictionary containing:
                - resume_skills: Skills found in resume
                - job_skills: Skills required by job
                - missing_skills: Skills in job but not in resume
                - matching_skills: Skills in both
        """
        resume_skills = self.extract_skills(resume_text)
        job_skills = self.extract_skills(job_description_text)
        
        missing_skills = job_skills - resume_skills
        matching_skills = job_skills & resume_skills
        
        return {
            'resume_skills': resume_skills,
            'job_skills': job_skills,
            'missing_skills': missing_skills,
            'matching_skills': matching_skills,
            'match_count': len(matching_skills),
            'total_required_skills': len(job_skills),
            'skill_match_percentage': (len(matching_skills) / len(job_skills) * 100) if job_skills else 0
        }
