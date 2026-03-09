"""
PDF text extraction module for resume processing.
Handles multi-page PDF files with comprehensive error handling.
"""

import PyPDF2
import os
from typing import Optional, List


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from a PDF file, handling multiple pages.
    
    This function reads a PDF file and extracts all text content from 
    every page, combining them into a single string.
    
    Args:
        file_path (str): Path to the PDF file to extract text from.
                        Can be absolute or relative path.
    
    Returns:
        str: Extracted text from all pages of the PDF.
             Returns empty string if file cannot be read.
    
    Raises:
        FileNotFoundError: If the PDF file does not exist.
        ValueError: If the file is not a valid PDF.
        IOError: If there's an error reading the file.
    
    Examples:
        >>> text = extract_text_from_pdf("resume.pdf")
        >>> print(text[:100])  # Print first 100 characters
        
        >>> # Handle errors
        >>> try:
        ...     text = extract_text_from_pdf("my_resume.pdf")
        ... except FileNotFoundError:
        ...     print("Resume file not found")
        ... except ValueError:
        ...     print("Invalid PDF file")
    """
    
    # Validate file path
    if not file_path:
        raise ValueError("File path cannot be empty")
    
    # Check if file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    
    # Check if file has .pdf extension
    if not file_path.lower().endswith('.pdf'):
        raise ValueError(f"File is not a PDF: {file_path}")
    
    # Check if file is readable
    if not os.access(file_path, os.R_OK):
        raise IOError(f"PDF file is not readable: {file_path}")
    
    extracted_text = ""
    
    try:
        # Open the PDF file in binary read mode
        with open(file_path, 'rb') as pdf_file:
            # Create PDF reader object
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            # Validate that PDF has pages
            num_pages = len(pdf_reader.pages)
            if num_pages == 0:
                raise ValueError("PDF file contains no pages")
            
            # Extract text from each page
            for page_num in range(num_pages):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                
                # Add page text to accumulated text
                if page_text:
                    extracted_text += page_text
                    # Add page separator for clarity
                    extracted_text += f"\n{'='*60}\n"
    
    except PyPDF2.PdfReadError as e:
        raise ValueError(f"Error reading PDF file: {str(e)}")
    except Exception as e:
        raise IOError(f"Unexpected error while extracting PDF text: {str(e)}")
    
    return extracted_text.strip()


def extract_text_from_pdf_with_metadata(file_path: str) -> dict:
    """
    Extract text and metadata from a PDF file.
    
    This advanced function extracts both text content and metadata
    (title, author, subject, pages count, etc.) from the PDF.
    
    Args:
        file_path (str): Path to the PDF file.
    
    Returns:
        dict: Dictionary containing:
            - 'text': Extracted text from all pages
            - 'num_pages': Total number of pages
            - 'author': Author name (if available)
            - 'title': Document title (if available)
            - 'subject': Document subject (if available)
            - 'creator': PDF creator application (if available)
            - 'producer': PDF producer (if available)
            - 'pages_data': List of text per page
    
    Examples:
        >>> result = extract_text_from_pdf_with_metadata("resume.pdf")
        >>> print(f"Pages: {result['num_pages']}")
        >>> print(f"Author: {result['author']}")
        >>> print(f"Text length: {len(result['text'])} characters")
    """
    
    # Validate file first
    if not file_path:
        raise ValueError("File path cannot be empty")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    
    if not file_path.lower().endswith('.pdf'):
        raise ValueError(f"File is not a PDF: {file_path}")
    
    result = {
        'text': '',
        'num_pages': 0,
        'author': None,
        'title': None,
        'subject': None,
        'creator': None,
        'producer': None,
        'pages_data': []
    }
    
    try:
        with open(file_path, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            # Get metadata
            if pdf_reader.metadata:
                result['author'] = pdf_reader.metadata.get('/Author')
                result['title'] = pdf_reader.metadata.get('/Title')
                result['subject'] = pdf_reader.metadata.get('/Subject')
                result['creator'] = pdf_reader.metadata.get('/Creator')
                result['producer'] = pdf_reader.metadata.get('/Producer')
            
            # Get number of pages
            result['num_pages'] = len(pdf_reader.pages)
            
            # Extract text from each page
            combined_text = ""
            for page_num in range(result['num_pages']):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                
                result['pages_data'].append(page_text)
                
                if page_text:
                    combined_text += page_text + f"\n{'='*60}\n"
            
            result['text'] = combined_text.strip()
    
    except PyPDF2.PdfReadError as e:
        raise ValueError(f"Error reading PDF file: {str(e)}")
    except Exception as e:
        raise IOError(f"Unexpected error: {str(e)}")
    
    return result


def extract_text_by_page(file_path: str) -> List[str]:
    """
    Extract text from each page separately.
    
    This function returns text as a list, where each element 
    contains the text from one page of the PDF.
    
    Args:
        file_path (str): Path to the PDF file.
    
    Returns:
        list: List of strings, each containing text from one page.
    
    Examples:
        >>> pages = extract_text_by_page("resume.pdf")
        >>> print(f"Resume has {len(pages)} pages")
        >>> print(f"Page 1 content: {pages[0][:100]}")
        >>> 
        >>> # Process each page
        >>> for i, page_text in enumerate(pages, 1):
        ...     print(f"Page {i} length: {len(page_text)} characters")
    """
    
    # Validate file
    if not file_path:
        raise ValueError("File path cannot be empty")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    
    if not file_path.lower().endswith('.pdf'):
        raise ValueError(f"File is not a PDF: {file_path}")
    
    pages_text = []
    
    try:
        with open(file_path, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            # Extract text from each page
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                pages_text.append(page_text if page_text else "")
    
    except PyPDF2.PdfReadError as e:
        raise ValueError(f"Error reading PDF file: {str(e)}")
    except Exception as e:
        raise IOError(f"Unexpected error: {str(e)}")
    
    return pages_text


def extract_text_from_pdf_safe(file_path: str) -> Optional[str]:
    """
    Extract text from PDF with graceful error handling.
    
    This is a safe version that returns None on error instead of raising
    exceptions. Useful for batch processing where you want to continue
    even if some PDFs fail.
    
    Args:
        file_path (str): Path to the PDF file.
    
    Returns:
        str: Extracted text, or None if extraction fails.
    
    Examples:
        >>> text = extract_text_from_pdf_safe("resume.pdf")
        >>> if text:
        ...     print(f"Successfully extracted {len(text)} characters")
        ... else:
        ...     print("Failed to extract text from PDF")
    """
    
    try:
        return extract_text_from_pdf(file_path)
    except FileNotFoundError as e:
        print(f"File not found: {file_path}")
        return None
    except ValueError as e:
        print(f"Invalid PDF: {str(e)}")
        return None
    except IOError as e:
        print(f"IO Error: {str(e)}")
        return None
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return None


def get_pdf_info(file_path: str) -> dict:
    """
    Get quick information about a PDF file without extracting full text.
    
    Args:
        file_path (str): Path to the PDF file.
    
    Returns:
        dict: Dictionary containing:
            - 'file_size': Size in bytes
            - 'num_pages': Number of pages
            - 'author': Author if available
            - 'title': Title if available
            - 'file_exists': Whether file exists
            - 'is_readable': Whether file is readable
            - 'is_valid_pdf': Whether it's a valid PDF
    
    Examples:
        >>> info = get_pdf_info("resume.pdf")
        >>> print(f"File size: {info['file_size']} bytes")
        >>> print(f"Pages: {info['num_pages']}")
    """
    
    info = {
        'file_size': 0,
        'num_pages': 0,
        'author': None,
        'title': None,
        'file_exists': False,
        'is_readable': False,
        'is_valid_pdf': False
    }
    
    # Check file existence
    if not os.path.exists(file_path):
        return info
    
    info['file_exists'] = True
    info['file_size'] = os.path.getsize(file_path)
    info['is_readable'] = os.access(file_path, os.R_OK)
    
    # Check if it's a PDF
    if not file_path.lower().endswith('.pdf'):
        return info
    
    # Try to read as PDF
    try:
        with open(file_path, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            info['is_valid_pdf'] = True
            info['num_pages'] = len(pdf_reader.pages)
            
            if pdf_reader.metadata:
                info['author'] = pdf_reader.metadata.get('/Author')
                info['title'] = pdf_reader.metadata.get('/Title')
    
    except Exception as e:
        info['is_valid_pdf'] = False
    
    return info


# Example usage and demonstration
if __name__ == "__main__":
    print("PDF Text Extraction Examples\n" + "="*60)
    
    # Example 1: Basic text extraction
    print("\n1. Basic Text Extraction:")
    print("-" * 60)
    try:
        # Create a simple test file for demonstration
        test_resume = "resumes/sample_resume.txt"
        if os.path.exists(test_resume):
            # For demonstration, show how to use with actual resume
            print("This example would work with: resumes/sample_resume.pdf")
            print("Usage: text = extract_text_from_pdf('resumes/sample_resume.pdf')")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 2: Extraction with metadata
    print("\n2. Extraction with Metadata:")
    print("-" * 60)
    print("""
    result = extract_text_from_pdf_with_metadata('resume.pdf')
    print(f"Pages: {result['num_pages']}")
    print(f"Author: {result['author']}")
    print(f"Text length: {len(result['text'])} characters")
    """)
    
    # Example 3: Page-by-page extraction
    print("\n3. Page-by-Page Extraction:")
    print("-" * 60)
    print("""
    pages = extract_text_by_page('resume.pdf')
    for i, page_text in enumerate(pages, 1):
        print(f"Page {i}: {len(page_text)} characters")
    """)
    
    # Example 4: Safe extraction
    print("\n4. Safe Extraction (No Exceptions):")
    print("-" * 60)
    print("""
    text = extract_text_from_pdf_safe('resume.pdf')
    if text:
        print(f"Extracted {len(text)} characters")
    else:
        print("Failed to extract text")
    """)
    
    # Example 5: Get PDF info
    print("\n5. Get PDF Information:")
    print("-" * 60)
    print("""
    info = get_pdf_info('resume.pdf')
    print(f"File size: {info['file_size']} bytes")
    print(f"Pages: {info['num_pages']}")
    print(f"Valid PDF: {info['is_valid_pdf']}")
    """)
    
    print("\n" + "="*60)
    print("Examples completed!")
