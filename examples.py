"""
Advanced examples and test cases for the Resume-Job Description Matching System.
"""

import os
from resume_matcher import ResumeMatcher
from text_processor import TextProcessor
from skill_extractor import SkillExtractor


def example_1_single_matching():
    """Example 1: Simple single resume to job matching."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Single Resume to Job Matching")
    print("="*60 + "\n")
    
    matcher = ResumeMatcher()
    
    resume_text = """
    JANE SMITH
    Senior Python Developer
    
    SKILLS
    Python, Django, Flask, PostgreSQL, React, Docker, AWS
    Machine Learning, Pandas, NumPy, Scikit-learn
    Git, Agile, Leadership, Problem solving
    
    EXPERIENCE
    5 years as Senior Python Developer
    Led team of 5 developers
    Built scalable microservices using Django and Docker
    Deployed applications on AWS
    Implemented machine learning models for data analysis
    """
    
    job_text = """
    Senior Python Developer
    
    REQUIREMENTS
    5+ years Python development
    Django or Flask experience
    Database design and SQL
    REST API development
    Docker and microservices
    AWS or cloud platforms
    Team leadership experience
    Machine learning knowledge preferred
    """
    
    report = matcher.match_resume_to_job(resume_text, job_text)
    return report


def example_2_text_processing():
    """Example 2: Text preprocessing demonstration."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Text Preprocessing Demonstration")
    print("="*60 + "\n")
    
    processor = TextProcessor()
    
    raw_text = """
    John is a Software Engineer @ TechCorp (http://techcorp.com).
    Contact: john.doe@email.com, Phone: (555) 123-4567
    He specializes in Python, JavaScript, and React!
    John loves building scalable APIs & microservices...
    """
    
    print("Original text:")
    print(raw_text)
    
    print("\nCleaned text:")
    cleaned = processor.clean_text(raw_text)
    print(cleaned)
    
    print("\nTop keywords:")
    keywords = processor.extract_keywords(raw_text, num_keywords=10)
    print(keywords)


def example_3_skill_extraction():
    """Example 3: Skill extraction demonstration."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Skill Extraction & Analysis")
    print("="*60 + "\n")
    
    extractor = SkillExtractor()
    
    resume_text = """
    TECHNICAL SKILLS
    Python, Java, JavaScript, React, Angular
    SQL, MongoDB, Redis, Elasticsearch
    Docker, Kubernetes, Jenkins, AWS
    Data Science, Machine Learning, TensorFlow
    """
    
    job_text = """
    REQUIRED SKILLS
    Java and Python
    Docker and Kubernetes
    AWS and cloud platforms
    Spark and Big Data
    Leadership and project management
    """
    
    print("Analyzing skills...")
    analysis = extractor.find_missing_skills(resume_text, job_text)
    
    print(f"\nResume Skills: {len(analysis['resume_skills'])}")
    print(f"  {', '.join(sorted(analysis['resume_skills']))}")
    
    print(f"\nJob Required Skills: {len(analysis['job_skills'])}")
    print(f"  {', '.join(sorted(analysis['job_skills']))}")
    
    print(f"\nMatching Skills: {analysis['match_count']}/{analysis['total_required_skills']} " +
          f"({analysis['skill_match_percentage']:.1f}%)")
    print(f"  {', '.join(sorted(analysis['matching_skills']))}")
    
    print(f"\nMissing Skills: {len(analysis['missing_skills'])}")
    if analysis['missing_skills']:
        print(f"  {', '.join(sorted(analysis['missing_skills']))}")


def example_4_batch_processing():
    """Example 4: Batch processing multiple resumes."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Batch Processing")
    print("="*60 + "\n")
    
    matcher = ResumeMatcher()
    
    # Create sample resumes
    resumes_dir = "resumes"
    os.makedirs(resumes_dir, exist_ok=True)
    
    resume_samples = {
        "candidate_1.txt": """
        ALICE JOHNSON
        5 years Python/Django experience
        Skills: Python, Django, PostgreSQL, React, Docker, AWS
        Led team of 3 developers
        Strong background in REST APIs and microservices
        """,
        
        "candidate_2.txt": """
        BOB WILLIAMS
        7 years full-stack development
        Skills: Java, Spring Boot, MySQL, Angular, Docker
        No Python experience
        Limited microservices knowledge
        """,
        
        "candidate_3.txt": """
        CAROL DAVIS
        10 years software architecture
        Skills: Python, Java, C++, SQL, Docker, Kubernetes, AWS, Machine Learning
        Extensive leadership and mentoring experience
        Expert in scalable systems design
        """
    }
    
    # Create sample resumes
    for filename, content in resume_samples.items():
        with open(os.path.join(resumes_dir, filename), "w") as f:
            f.write(content)
    
    # Create sample job
    jobs_dir = "jobs"
    os.makedirs(jobs_dir, exist_ok=True)
    
    job_content = """
    Senior Python Developer - Remote Position
    
    REQUIREMENTS
    5+ years Python development experience
    Django or Flask expertise
    PostgreSQL and SQL knowledge
    REST API and microservices design
    Docker and container technologies
    AWS cloud platform experience
    Leadership and mentoring skills
    """
    
    with open(os.path.join(jobs_dir, "senior_python.txt"), "w") as f:
        f.write(job_content)
    
    # Perform batch matching
    resume_paths = [os.path.join(resumes_dir, f) for f in resume_samples.keys()]
    job_path = os.path.join(jobs_dir, "senior_python.txt")
    
    print("Matching candidates to position...\n")
    results_df = matcher.batch_match(resume_paths, job_path, verbose=False)
    
    # Display results
    if 'error' not in results_df.columns or not results_df['error'].any():
        display_cols = [col for col in ['resume_file', 'match_percentage', 'skill_match_percentage', 'recommendation'] 
                       if col in results_df.columns]
        print(results_df[display_cols].to_string(index=False))
    
    return results_df


def example_5_similarity_scores():
    """Example 5: Understanding similarity scores."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Understanding Similarity Scores")
    print("="*60 + "\n")
    
    matcher = ResumeMatcher()
    
    # Perfect match
    text = "Python Django REST API microservices Docker AWS PostgreSQL"
    print("Perfect Match:")
    score = matcher.calculate_similarity(text, text)
    print(f"  Text vs. Itself: {score:.4f} ({score*100:.2f}%)")
    
    # Very similar
    resume = "I have experience with Python, Django, and REST APIs"
    job = "We need Python, Django, and REST API expertise"
    print("\nVery Similar:")
    score = matcher.calculate_similarity(resume, job)
    print(f"  Resume vs. Job: {score:.4f} ({score*100:.2f}%)")
    
    # Partially relevant
    resume = "JavaScript React frontend development"
    job = "Python Django backend development"
    print("\nPartially Relevant:")
    score = matcher.calculate_similarity(resume, job)
    print(f"  Resume vs. Job: {score:.4f} ({score*100:.2f}%)")
    
    # Completely different
    resume = "Professional chef with 10 years cooking experience"
    job = "Software engineer with Python expertise required"
    print("\nCompletely Different:")
    score = matcher.calculate_similarity(resume, job)
    print(f"  Resume vs. Job: {score:.4f} ({score*100:.2f}%)")


def example_6_keyword_analysis():
    """Example 6: Keyword extraction and analysis."""
    print("\n" + "="*60)
    print("EXAMPLE 6: Keyword Extraction & Analysis")
    print("="*60 + "\n")
    
    processor = TextProcessor()
    
    text = """
    As a Senior Software Engineer, I have extensive experience in Python development,
    building scalable web applications using Django and Flask frameworks.
    I'm proficient in database design with PostgreSQL and MongoDB.
    My expertise includes REST API development, microservices architecture,
    Docker containerization, and AWS cloud deployment.
    I've led teams of developers in Agile environments and contributed to
    critical infrastructure projects. I'm passionate about code quality,
    testing, and continuous integration. I also have machine learning experience
    with TensorFlow and scikit-learn.
    """
    
    print("Text:")
    print(text[:200] + "...\n")
    
    top_keywords = processor.extract_keywords(text, num_keywords=20)
    print("Top 20 Keywords:")
    for i, keyword in enumerate(top_keywords, 1):
        print(f"  {i:2d}. {keyword}")


def main():
    """Run all examples."""
    
    examples = [
        ("Single Matching", example_1_single_matching),
        ("Text Processing", example_2_text_processing),
        ("Skill Extraction", example_3_skill_extraction),
        ("Batch Processing", example_4_batch_processing),
        ("Similarity Scores", example_5_similarity_scores),
        ("Keyword Analysis", example_6_keyword_analysis),
    ]
    
    print("\n" + "="*60)
    print("RESUME MATCHING SYSTEM - ADVANCED EXAMPLES")
    print("="*60)
    
    for i, (name, func) in enumerate(examples, 1):
        try:
            func()
        except Exception as e:
            print(f"\nError in {name}: {str(e)}")
    
    print("\n" + "="*60)
    print("All examples completed!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
