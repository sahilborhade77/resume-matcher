"""
Demonstration and test cases for PDF text extraction functions.
"""

import os
from pdf_extractor import (
    extract_text_from_pdf,
    extract_text_from_pdf_with_metadata,
    extract_text_by_page,
    extract_text_from_pdf_safe,
    get_pdf_info
)


def demo_basic_extraction():
    """Demo: Basic PDF text extraction."""
    print("\n" + "="*70)
    print("DEMO 1: Basic PDF Text Extraction")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import extract_text_from_pdf
    >>> 
    >>> # Extract text from a PDF resume
    >>> text = extract_text_from_pdf('resumes/my_resume.pdf')
    >>> 
    >>> # Print first 200 characters
    >>> print(text[:200])
    "John Doe
    Senior Software Engineer
    Email: john.doe@example.com
    ..."
    >>> 
    >>> # Get total length
    >>> print(f"Total characters: {len(text)}")
    "Total characters: 3456"
    """)


def demo_error_handling():
    """Demo: Error handling for invalid files."""
    print("\n" + "="*70)
    print("DEMO 2: Error Handling")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import extract_text_from_pdf
    >>> 
    >>> # Handle missing file
    >>> try:
    ...     text = extract_text_from_pdf('nonexistent.pdf')
    ... except FileNotFoundError as e:
    ...     print(f"Error: {e}")
    "Error: PDF file not found: nonexistent.pdf"
    >>> 
    >>> # Handle non-PDF file
    >>> try:
    ...     text = extract_text_from_pdf('resume.txt')
    ... except ValueError as e:
    ...     print(f"Error: {e}")
    "Error: File is not a PDF: resume.txt"
    """)


def demo_multiple_pages():
    """Demo: Handling multiple page PDFs."""
    print("\n" + "="*70)
    print("DEMO 3: Multiple Page PDFs")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import extract_text_by_page
    >>> 
    >>> # Extract text page by page
    >>> pages = extract_text_by_page('multipage_resume.pdf')
    >>> 
    >>> # Print number of pages
    >>> print(f"Resume has {len(pages)} pages")
    "Resume has 2 pages"
    >>> 
    >>> # Access individual pages
    >>> page_1_text = pages[0]
    >>> page_2_text = pages[1]
    >>> 
    >>> # Process each page
    >>> for i, page_text in enumerate(pages, 1):
    ...     print(f"Page {i}: {len(page_text)} characters")
    "Page 1: 2000 characters"
    "Page 2: 1500 characters"
    """)


def demo_metadata():
    """Demo: Extract metadata along with text."""
    print("\n" + "="*70)
    print("DEMO 4: Extract Metadata")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import extract_text_from_pdf_with_metadata
    >>> 
    >>> # Extract text and metadata
    >>> result = extract_text_from_pdf_with_metadata('resume.pdf')
    >>> 
    >>> # Access metadata
    >>> print(f"Pages: {result['num_pages']}")
    "Pages: 2"
    >>> print(f"Author: {result['author']}")
    "Author: John Doe"
    >>> print(f"Title: {result['title']}")
    "Title: John Doe - Resume"
    >>> 
    >>> # Access extracted text
    >>> text = result['text']
    >>> 
    >>> # Access per-page data
    >>> pages = result['pages_data']
    >>> print(f"Page 1 length: {len(pages[0])} characters")
    "Page 1 length: 2000 characters"
    """)


def demo_safe_extraction():
    """Demo: Safe extraction for batch processing."""
    print("\n" + "="*70)
    print("DEMO 5: Safe Extraction (No Exceptions)")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import extract_text_from_pdf_safe
    >>> 
    >>> # Safe extraction - returns None on error
    >>> text = extract_text_from_pdf_safe('resume.pdf')
    >>> 
    >>> if text:
    ...     print(f"Successfully extracted {len(text)} characters")
    ... else:
    ...     print("Failed to extract text")
    "Successfully extracted 3456 characters"
    >>> 
    >>> # Batch processing with error handling
    >>> import os
    >>> resume_files = os.listdir('resumes')
    >>> 
    >>> for resume_file in resume_files:
    ...     if resume_file.endswith('.pdf'):
    ...         text = extract_text_from_pdf_safe(f'resumes/{resume_file}')
    ...         if text:
    ...             print(f"✓ {resume_file}: {len(text)} characters")
    ...         else:
    ...             print(f"✗ {resume_file}: Failed to extract")
    "✓ john_resume.pdf: 3456 characters"
    "✗ corrupted_resume.pdf: Failed to extract"
    "✓ jane_resume.pdf: 2891 characters"
    """)


def demo_pdf_info():
    """Demo: Get PDF information."""
    print("\n" + "="*70)
    print("DEMO 6: Get PDF Information")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import get_pdf_info
    >>> 
    >>> # Get PDF information
    >>> info = get_pdf_info('resume.pdf')
    >>> 
    >>> print(f"File size: {info['file_size']} bytes")
    "File size: 245382 bytes"
    >>> print(f"Pages: {info['num_pages']}")
    "Pages: 2"
    >>> print(f"Author: {info['author']}")
    "Author: John Doe"
    >>> print(f"Valid PDF: {info['is_valid_pdf']}")
    "Valid PDF: True"
    >>> print(f"Readable: {info['is_readable']}")
    "Readable: True"
    >>> 
    >>> # Check file status
    >>> if info['file_exists'] and info['is_valid_pdf']:
    ...     print(f"Ready to process: {info['num_pages']} pages")
    ... else:
    ...     print("File not ready for processing")
    "Ready to process: 2 pages"
    """)


def demo_integration_with_matching():
    """Demo: Integration with resume matcher."""
    print("\n" + "="*70)
    print("DEMO 7: Integration with Resume Matcher")
    print("="*70)
    
    print("""
    >>> from pdf_extractor import extract_text_from_pdf_safe
    >>> from resume_matcher import ResumeMatcher
    >>> 
    >>> # Extract resume text
    >>> resume_text = extract_text_from_pdf_safe('resumes/john_doe.pdf')
    >>> job_text = open('jobs/senior_developer.txt').read()
    >>> 
    >>> if resume_text:
    ...     # Match resume to job
    ...     matcher = ResumeMatcher()
    ...     report = matcher.match_resume_to_job(resume_text, job_text)
    ...     
    ...     print(f"Match Score: {report['match_percentage']:.1f}%")
    ...     print(f"Missing Skills: {report['missing_skills']}")
    ... else:
    ...     print("Could not extract resume text")
    "Match Score: 78.5%"
    "Missing Skills: ['golang', 'kubernetes']"
    """)


def demo_batch_processing():
    """Demo: Batch process multiple PDFs."""
    print("\n" + "="*70)
    print("DEMO 8: Batch Processing Multiple PDFs")
    print("="*70)
    
    print("""
    >>> import os
    >>> from pdf_extractor import extract_text_from_pdf_safe
    >>> from resume_matcher import ResumeMatcher
    >>> 
    >>> matcher = ResumeMatcher()
    >>> job_text = open('jobs/position.txt').read()
    >>> 
    >>> # Process all PDFs in resumes folder
    >>> results = []
    >>> 
    >>> for filename in os.listdir('resumes'):
    ...     if filename.endswith('.pdf'):
    ...         filepath = f'resumes/{filename}'
    ...         
    ...         # Extract text safely
    ...         resume_text = extract_text_from_pdf_safe(filepath)
    ...         
    ...         if resume_text:
    ...             # Match to job
    ...             report = matcher.match_resume_to_job(
    ...                 resume_text, 
    ...                 job_text, 
    ...                 verbose=False
    ...             )
    ...             report['filename'] = filename
    ...             results.append(report)
    >>> 
    >>> # Sort by match percentage
    >>> results.sort(key=lambda x: x['match_percentage'], reverse=True)
    >>> 
    >>> # Display top 3 candidates
    >>> for i, result in enumerate(results[:3], 1):
    ...     print(f"{i}. {result['filename']}: {result['match_percentage']:.1f}%")
    "1. john_doe.pdf: 82.5%"
    "2. jane_smith.pdf: 76.3%"
    "3. bob_wilson.pdf: 71.8%"
    """)


def demo_error_scenarios():
    """Demo: Common error scenarios."""
    print("\n" + "="*70)
    print("DEMO 9: Common Error Scenarios & Solutions")
    print("="*70)
    
    print("""
    SCENARIO 1: PDF File Not Found
    ───────────────────────────────
    >>> from pdf_extractor import extract_text_from_pdf
    >>> text = extract_text_from_pdf('nonexistent.pdf')
    FileNotFoundError: PDF file not found: nonexistent.pdf
    
    SOLUTION:
    >>> import os
    >>> if os.path.exists('resume.pdf'):
    ...     text = extract_text_from_pdf('resume.pdf')
    ... else:
    ...     print("File not found")
    
    
    SCENARIO 2: Invalid PDF File
    ────────────────────────────
    >>> text = extract_text_from_pdf('document.txt')
    ValueError: File is not a PDF: document.txt
    
    SOLUTION:
    >>> if filename.lower().endswith('.pdf'):
    ...     text = extract_text_from_pdf(filename)
    
    
    SCENARIO 3: Corrupted PDF
    ────────────────────────
    >>> text = extract_text_from_pdf('corrupted.pdf')
    ValueError: Error reading PDF file: ...
    
    SOLUTION:
    >>> from pdf_extractor import extract_text_from_pdf_safe
    >>> text = extract_text_from_pdf_safe('corrupted.pdf')
    >>> if text:
    ...     print(f"Extracted {len(text)} characters")
    >>> else:
    ...     print("Could not extract text")
    
    
    SCENARIO 4: Permission Denied
    ──────────────────────────────
    >>> text = extract_text_from_pdf('protected.pdf')
    IOError: PDF file is not readable: protected.pdf
    
    SOLUTION:
    >>> import os
    >>> if os.access('protected.pdf', os.R_OK):
    ...     text = extract_text_from_pdf('protected.pdf')
    
    
    SCENARIO 5: Empty PDF
    ────────────────────
    >>> text = extract_text_from_pdf('empty.pdf')
    ValueError: PDF file contains no pages
    
    SOLUTION:
    >>> from pdf_extractor import get_pdf_info
    >>> info = get_pdf_info('empty.pdf')
    >>> if info['num_pages'] > 0:
    ...     text = extract_text_from_pdf('empty.pdf')
    """)


def demo_performance_tips():
    """Demo: Performance tips and best practices."""
    print("\n" + "="*70)
    print("DEMO 10: Performance Tips & Best Practices")
    print("="*70)
    
    print("""
    TIP 1: Use Safe Extraction for Batch Processing
    ────────────────────────────────────────────────
    # Instead of try-except for each file, use safe extraction:
    >>> from pdf_extractor import extract_text_from_pdf_safe
    >>> for filename in files:
    ...     text = extract_text_from_pdf_safe(filename)
    ...     if text:
    ...         process(text)
    
    
    TIP 2: Check File Information Before Processing
    ────────────────────────────────────────────────
    # Skip invalid files early:
    >>> from pdf_extractor import get_pdf_info
    >>> info = get_pdf_info('resume.pdf')
    >>> if info['is_valid_pdf'] and info['num_pages'] > 0:
    ...     text = extract_text_from_pdf('resume.pdf')
    
    
    TIP 3: Process Pages Separately for Large PDFs
    ──────────────────────────────────────────────
    # For memory efficiency with large PDFs:
    >>> from pdf_extractor import extract_text_by_page
    >>> pages = extract_text_by_page('resume.pdf')
    >>> for i, page_text in enumerate(pages):
    ...     process_page(i, page_text)
    
    
    TIP 4: Cache Extracted Text
    ────────────────────────────
    # Don't re-extract same PDF multiple times:
    >>> cache = {}
    >>> def get_resume_text(filename):
    ...     if filename not in cache:
    ...         cache[filename] = extract_text_from_pdf_safe(filename)
    ...     return cache[filename]
    
    
    TIP 5: Use Metadata for Quick Validation
    ────────────────────────────────────────
    # Check document info without full extraction:
    >>> from pdf_extractor import get_pdf_info
    >>> info = get_pdf_info('resume.pdf')
    >>> if info['file_size'] > 5000000:  # 5MB
    ...     print("Warning: Large file")
    """)


def main():
    """Run all demonstrations."""
    
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  PDF TEXT EXTRACTION - COMPLETE DEMONSTRATION".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    demos = [
        demo_basic_extraction,
        demo_error_handling,
        demo_multiple_pages,
        demo_metadata,
        demo_safe_extraction,
        demo_pdf_info,
        demo_integration_with_matching,
        demo_batch_processing,
        demo_error_scenarios,
        demo_performance_tips,
    ]
    
    for demo_func in demos:
        try:
            demo_func()
        except Exception as e:
            print(f"Error in {demo_func.__name__}: {e}")
    
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  All demonstrations completed!".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70 + "\n")


if __name__ == "__main__":
    main()
