"""
Main script demonstrating the Resume-Job Description Matching System.
"""

import os
from resume_matcher import ResumeMatcher


def main():
    """Main function to demonstrate the matching system."""
    
    print("\n" + "="*60)
    print("RESUME-JOB DESCRIPTION MATCHING SYSTEM")
    print("="*60 + "\n")
    
    # Initialize matcher
    matcher = ResumeMatcher()
    
    # Define paths
    resumes_dir = "resumes"
    jobs_dir = "jobs"
    
    # Check if sample data exists
    sample_resume = os.path.join(resumes_dir, "sample_resume.txt")
    sample_job = os.path.join(jobs_dir, "sample_job.txt")
    
    # If sample files don't exist, create them
    if not os.path.exists(sample_resume) or not os.path.exists(sample_job):
        print("Sample data files not found. Creating sample data...")
        create_sample_data()
        print("Sample data created successfully.\n")
    
    # Example 1: Match single resume to single job
    print("\n" + "-"*60)
    print("EXAMPLE 1: Single Resume to Single Job Matching")
    print("-"*60)
    
    if os.path.exists(sample_resume) and os.path.exists(sample_job):
        report = matcher.match_resume_file_to_job_file(sample_resume, sample_job)
    
    # Example 2: Batch processing multiple resumes
    print("\n" + "-"*60)
    print("EXAMPLE 2: Batch Processing Multiple Resumes")
    print("-"*60)
    
    resume_files = [f for f in os.listdir(resumes_dir) if f.endswith(('.txt', '.pdf'))]
    job_files = [f for f in os.listdir(jobs_dir) if f.endswith('.txt')]
    
    if resume_files and job_files:
        print(f"\nFound {len(resume_files)} resume(s) and {len(job_files)} job description(s)")
        print(f"Resumes: {resume_files}")
        print(f"Jobs: {job_files}\n")
        
        # Match all resumes to all jobs
        for job_file in job_files:
            job_path = os.path.join(jobs_dir, job_file)
            resume_paths = [os.path.join(resumes_dir, r) for r in resume_files]
            
            print(f"\nMatching resumes to: {job_file}")
            results_df = matcher.batch_match(resume_paths, job_path, verbose=False)
            
            # Display results
            if 'error' not in results_df.columns or not results_df['error'].any():
                display_cols = [col for col in ['resume_file', 'match_percentage', 'skill_match_percentage'] 
                               if col in results_df.columns]
                print("\nTop Matches:")
                print(results_df[display_cols].to_string(index=False))
    else:
        print(f"\nNo resume or job description files found in {resumes_dir} or {jobs_dir}")
    
    print("\n" + "="*60)
    print("Demo completed. You can now:")
    print("1. Add your resume files (.pdf or .txt) to the 'resumes' folder")
    print("2. Add job descriptions (.txt) to the 'jobs' folder")
    print("3. Run this script again to see the matches")
    print("="*60 + "\n")


def create_sample_data():
    """Create sample resume and job description files."""
    
    sample_resume_content = """
    JOHN DOE
    Email: john.doe@email.com
    Phone: (123) 456-7890
    
    PROFESSIONAL SUMMARY
    Experienced Software Engineer with 5 years of experience in full-stack web development.
    Proficient in Python, JavaScript, and React. Strong background in machine learning and data analysis.
    Passionate about building scalable applications and mentoring junior developers.
    
    TECHNICAL SKILLS
    Programming Languages: Python, JavaScript, TypeScript, Java, SQL
    Web Frameworks: Django, Flask, React, Node.js, Express
    Databases: PostgreSQL, MongoDB, Redis, Firebase
    Machine Learning: TensorFlow, Scikit-learn, Pandas, NumPy
    Cloud Platforms: AWS, Google Cloud
    DevOps: Docker, Kubernetes, Jenkins, GitHub Actions
    Tools: Git, Jira, Postman, VS Code
    
    PROFESSIONAL EXPERIENCE
    
    Senior Software Engineer - Tech Corp (2022 - Present)
    - Developed full-stack web applications using Python and React
    - Led team of 3 junior developers in agile environment
    - Implemented machine learning models for data analysis
    - Deployed applications on AWS using Docker and Kubernetes
    - Improved application performance by 40% through optimization
    
    Software Engineer - StartUp Inc (2019 - 2022)
    - Built REST APIs using Flask and Django
    - Designed and maintained MongoDB databases
    - Implemented CI/CD pipelines using Jenkins
    - Developed frontend components using React
    - Participated in code reviews and technical documentation
    
    Junior Developer - Web Solutions (2018 - 2019)
    - Developed web applications using JavaScript and jQuery
    - Assisted in database design and SQL query optimization
    - Fixed bugs and maintained legacy code
    
    EDUCATION
    Bachelor of Science in Computer Science
    University of Technology (2018)
    
    CERTIFICATIONS
    AWS Certified Solutions Architect
    Certified Kubernetes Administrator
    
    PROJECTS
    - E-commerce Platform: Built full-stack application with Python, React, PostgreSQL
    - Data Analysis Dashboard: Created ML-powered analytics using TensorFlow and React
    - Microservices Architecture: Deployed containerized applications using Docker and Kubernetes
    """
    
    sample_job_content = """
    JOB POSTING: Senior Full-Stack Developer
    
    Company: Tech Innovations Inc.
    Location: Remote
    Salary: $120,000 - $150,000
    
    ABOUT THE ROLE
    We are seeking an experienced Senior Full-Stack Developer to join our growing team.
    You will work on cutting-edge web applications and lead technical initiatives.
    
    KEY RESPONSIBILITIES
    - Develop and maintain full-stack web applications
    - Design and implement REST APIs and microservices
    - Architect scalable database solutions
    - Lead code reviews and mentor junior developers
    - Collaborate with product and design teams
    - Implement CI/CD pipelines and DevOps practices
    - Optimize application performance and security
    
    REQUIRED SKILLS
    - 5+ years of software development experience
    - Strong proficiency in Python and JavaScript
    - Experience with React or similar frontend frameworks
    - Database design and SQL expertise
    - Experience with REST APIs and microservices
    - Git version control
    - Agile methodologies
    - Problem-solving and analytical skills
    - Excellent communication and teamwork abilities
    
    PREFERRED SKILLS
    - Experience with machine learning libraries (TensorFlow, Scikit-learn, Pandas)
    - Cloud platform experience (AWS, Google Cloud, Azure)
    - Docker and Kubernetes
    - TypeScript
    - Jenkins or similar CI/CD tools
    - NoSQL databases (MongoDB, Redis)
    - Leadership and mentoring experience
    
    EDUCATION
    - Bachelor's degree in Computer Science or related field
    - Or equivalent professional experience
    
    WHAT WE OFFER
    - Competitive salary
    - Health insurance and benefits
    - Remote work flexibility
    - Professional development opportunities
    - Collaborative team environment
    - Stock options
    
    HOW TO APPLY
    Submit your resume and a cover letter to: careers@techinnovations.com
    """
    
    # Create sample files
    os.makedirs("resumes", exist_ok=True)
    os.makedirs("jobs", exist_ok=True)
    
    with open("resumes/sample_resume.txt", "w") as f:
        f.write(sample_resume_content)
    
    with open("jobs/sample_job.txt", "w") as f:
        f.write(sample_job_content)


if __name__ == "__main__":
    main()
