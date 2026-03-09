"""
Text preprocessing and cleaning module for resume and job description matching.
"""

import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


class TextProcessor:
    """Handles text preprocessing and cleaning."""
    
    def __init__(self):
        """Initialize the text processor with stopwords."""
        self.stop_words = set(stopwords.words('english'))
    
    def lowercase(self, text):
        """Convert text to lowercase."""
        return text.lower()
    
    def remove_punctuation(self, text):
        """Remove punctuation from text."""
        return text.translate(str.maketrans('', '', string.punctuation))
    
    def remove_extra_whitespace(self, text):
        """Remove extra whitespace from text."""
        return ' '.join(text.split())
    
    def remove_stopwords(self, text):
        """Remove stopwords from text."""
        words = word_tokenize(text)
        filtered_words = [word for word in words if word not in self.stop_words]
        return ' '.join(filtered_words)
    
    def remove_urls(self, text):
        """Remove URLs from text."""
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        return re.sub(url_pattern, '', text)
    
    def remove_emails(self, text):
        """Remove email addresses from text."""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return re.sub(email_pattern, '', text)
    
    def clean_text(self, text):
        """
        Apply all cleaning operations to text.
        
        Args:
            text (str): Raw text to clean
            
        Returns:
            str: Cleaned text
        """
        # Remove URLs and emails
        text = self.remove_urls(text)
        text = self.remove_emails(text)
        
        # Convert to lowercase
        text = self.lowercase(text)
        
        # Remove punctuation
        text = self.remove_punctuation(text)
        
        # Remove extra whitespace
        text = self.remove_extra_whitespace(text)
        
        # Remove stopwords
        text = self.remove_stopwords(text)
        
        # Final whitespace cleanup
        text = self.remove_extra_whitespace(text)
        
        return text
    
    def extract_keywords(self, text, num_keywords=20):
        """
        Extract top keywords from text.
        
        Args:
            text (str): Text to extract keywords from
            num_keywords (int): Number of top keywords to return
            
        Returns:
            list: List of top keywords
        """
        from collections import Counter
        
        # Clean the text
        cleaned = self.clean_text(text)
        
        # Extract words
        words = word_tokenize(cleaned)
        
        # Count word frequencies
        word_freq = Counter(words)
        
        # Get top keywords
        top_keywords = word_freq.most_common(num_keywords)
        
        return [keyword for keyword, freq in top_keywords]
