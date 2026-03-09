"""
Text preprocessing module for NLP tasks.
Handles text cleaning, normalization, tokenization, and stopword removal.
"""

import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from typing import List, Tuple

# Download required NLTK data on import
def _download_nltk_resources():
    """Download required NLTK resources if not already present."""
    resources = [
        ('tokenizers/punkt_tab', 'punkt_tab'),
        ('tokenizers/punkt', 'punkt'),
        ('corpora/stopwords', 'stopwords'),
    ]
    
    for resource_path, resource_name in resources:
        try:
            nltk.data.find(resource_path)
            break
        except LookupError:
            continue
    else:
        # If punkt_tab doesn't exist, try to download it
        try:
            nltk.download('punkt_tab', quiet=True)
        except:
            try:
                nltk.download('punkt', quiet=True)
            except:
                pass
    
    # Always try to get stopwords
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        try:
            nltk.download('stopwords', quiet=True)
        except:
            pass

_download_nltk_resources()


def preprocess_text(text: str, remove_stopwords: bool = True) -> str:
    """
    Preprocess text for NLP tasks with complete cleaning pipeline.
    
    This function performs the following steps:
    1. Convert text to lowercase
    2. Remove punctuation
    3. Tokenize the text
    4. Remove stopwords (optional)
    5. Return cleaned text string
    
    Args:
        text (str): Raw text to preprocess.
        remove_stopwords (bool): Whether to remove stopwords (default: True).
    
    Returns:
        str: Cleaned text string with processed tokens joined by spaces.
    
    Examples:
        >>> text = "Hello, World! This is a TEST."
        >>> cleaned = preprocess_text(text)
        >>> print(cleaned)
        "hello world test"
        
        >>> # Keep stopwords if needed
        >>> cleaned = preprocess_text(text, remove_stopwords=False)
        >>> print(cleaned)
        "hello world is a test"
    """
    
    if not text or not isinstance(text, str):
        return ""
    
    # Step 1: Convert to lowercase
    text = text.lower()
    
    # Step 2: Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Step 3: Tokenize the text
    tokens = word_tokenize(text)
    
    # Step 4: Remove stopwords (optional)
    if remove_stopwords:
        stop_words = set(stopwords.words('english'))
        tokens = [token for token in tokens if token not in stop_words]
    
    # Step 5: Return cleaned text string
    cleaned_text = ' '.join(tokens)
    
    return cleaned_text


def preprocess_text_advanced(
    text: str,
    remove_stopwords: bool = True,
    remove_numbers: bool = False,
    min_token_length: int = 1,
    to_lowercase: bool = True
) -> str:
    """
    Advanced text preprocessing with customizable options.
    
    Args:
        text (str): Raw text to preprocess.
        remove_stopwords (bool): Remove English stopwords (default: True).
        remove_numbers (bool): Remove numeric tokens (default: False).
        min_token_length (int): Minimum token length to keep (default: 1).
        to_lowercase (bool): Convert to lowercase (default: True).
    
    Returns:
        str: Cleaned text string.
    
    Examples:
        >>> text = "The project costs $500 in 2024!"
        >>> cleaned = preprocess_text_advanced(
        ...     text,
        ...     remove_numbers=True,
        ...     min_token_length=2
        ... )
        >>> print(cleaned)
        "project costs"
    """
    
    if not text or not isinstance(text, str):
        return ""
    
    # Convert to lowercase
    if to_lowercase:
        text = text.lower()
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Filter tokens based on options
    filtered_tokens = []
    stop_words = set(stopwords.words('english')) if remove_stopwords else set()
    
    for token in tokens:
        # Skip if it's a stopword
        if remove_stopwords and token in stop_words:
            continue
        
        # Skip if it's a number
        if remove_numbers and token.isdigit():
            continue
        
        # Skip if too short
        if len(token) < min_token_length:
            continue
        
        filtered_tokens.append(token)
    
    return ' '.join(filtered_tokens)


def get_tokens(text: str, remove_stopwords: bool = True) -> List[str]:
    """
    Preprocess text and return list of tokens.
    
    Args:
        text (str): Raw text to preprocess.
        remove_stopwords (bool): Remove stopwords (default: True).
    
    Returns:
        list: List of preprocessed tokens.
    
    Examples:
        >>> text = "Machine Learning is awesome!"
        >>> tokens = get_tokens(text)
        >>> print(tokens)
        ['machine', 'learning', 'awesome']
    """
    
    if not text or not isinstance(text, str):
        return []
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Remove stopwords
    if remove_stopwords:
        stop_words = set(stopwords.words('english'))
        tokens = [token for token in tokens if token not in stop_words]
    
    return tokens


def preprocess_sentences(text: str, remove_stopwords: bool = True) -> List[str]:
    """
    Preprocess text at sentence level.
    
    Splits text into sentences and preprocesses each sentence.
    
    Args:
        text (str): Raw text to preprocess.
        remove_stopwords (bool): Remove stopwords (default: True).
    
    Returns:
        list: List of preprocessed sentences.
    
    Examples:
        >>> text = "This is sentence one. This is sentence two!"
        >>> sentences = preprocess_sentences(text)
        >>> print(sentences)
        ['sentence one', 'sentence two']
    """
    
    if not text or not isinstance(text, str):
        return []
    
    # Split into sentences
    sentences = sent_tokenize(text)
    
    # Preprocess each sentence
    processed_sentences = [
        preprocess_text(sentence, remove_stopwords) 
        for sentence in sentences
    ]
    
    # Filter out empty strings
    processed_sentences = [s for s in processed_sentences if s.strip()]
    
    return processed_sentences


def get_stopwords(language: str = 'english') -> set:
    """
    Get the set of stopwords for a language.
    
    Args:
        language (str): Language code (default: 'english').
    
    Returns:
        set: Set of stopwords for the language.
    
    Examples:
        >>> stopwords = get_stopwords('english')
        >>> print(f"English stopwords: {len(stopwords)}")
        "English stopwords: 179"
        >>> print('the' in stopwords)
        "True"
    """
    
    try:
        return set(stopwords.words(language))
    except Exception as e:
        print(f"Error loading stopwords for {language}: {e}")
        return set()


def remove_extra_whitespace(text: str) -> str:
    """
    Remove extra whitespace from text.
    
    Args:
        text (str): Text with extra whitespace.
    
    Returns:
        str: Text with normalized whitespace.
    
    Examples:
        >>> text = "Hello    world    test"
        >>> cleaned = remove_extra_whitespace(text)
        >>> print(cleaned)
        "Hello world test"
    """
    
    return ' '.join(text.split())


def remove_special_characters(text: str, keep_chars: str = "") -> str:
    """
    Remove special characters from text.
    
    Args:
        text (str): Text with special characters.
        keep_chars (str): Characters to keep (default: "").
    
    Returns:
        str: Text with special characters removed.
    
    Examples:
        >>> text = "Hello@World#2024!"
        >>> cleaned = remove_special_characters(text)
        >>> print(cleaned)
        "HelloWorld2024"
    """
    
    if not text:
        return ""
    
    # Create pattern for characters to remove
    pattern = f"[^a-zA-Z0-9\\s{re.escape(keep_chars)}]"
    return re.sub(pattern, '', text)


def remove_urls(text: str) -> str:
    """
    Remove URLs from text.
    
    Args:
        text (str): Text containing URLs.
    
    Returns:
        str: Text without URLs.
    
    Examples:
        >>> text = "Visit http://example.com for more info"
        >>> cleaned = remove_urls(text)
        >>> print(cleaned)
        "Visit  for more info"
    """
    
    if not text:
        return ""
    
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    return re.sub(url_pattern, '', text)


def remove_emails(text: str) -> str:
    """
    Remove email addresses from text.
    
    Args:
        text (str): Text containing emails.
    
    Returns:
        str: Text without email addresses.
    
    Examples:
        >>> text = "Contact john@example.com for details"
        >>> cleaned = remove_emails(text)
        >>> print(cleaned)
        "Contact  for details"
    """
    
    if not text:
        return ""
    
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.sub(email_pattern, '', text)


def remove_numbers(text: str) -> str:
    """
    Remove numbers from text.
    
    Args:
        text (str): Text containing numbers.
    
    Returns:
        str: Text without numbers.
    
    Examples:
        >>> text = "In 2024, we had 500 employees"
        >>> cleaned = remove_numbers(text)
        >>> print(cleaned)
        "In , we had  employees"
    """
    
    if not text:
        return ""
    
    return re.sub(r'\d+', '', text)


def normalize_whitespace(text: str) -> str:
    """
    Normalize all whitespace in text.
    
    Removes leading/trailing whitespace and reduces multiple spaces to single space.
    
    Args:
        text (str): Raw text.
    
    Returns:
        str: Text with normalized whitespace.
    
    Examples:
        >>> text = "  Hello   world  test  "
        >>> normalized = normalize_whitespace(text)
        >>> print(repr(normalized))
        "'Hello world test'"
    """
    
    if not text:
        return ""
    
    return ' '.join(text.split())


def text_statistics(text: str) -> dict:
    """
    Get statistics about preprocessed text.
    
    Args:
        text (str): Raw text.
    
    Returns:
        dict: Dictionary containing text statistics.
    
    Examples:
        >>> text = "Hello, World! This is a test."
        >>> stats = text_statistics(text)
        >>> print(f"Characters: {stats['char_count']}")
        "Characters: 30"
        >>> print(f"Words: {stats['word_count']}")
        "Words: 6"
    """
    
    if not text:
        return {
            'char_count': 0,
            'word_count': 0,
            'sentence_count': 0,
            'avg_word_length': 0,
            'avg_sentence_length': 0
        }
    
    # Character count
    char_count = len(text)
    
    # Tokenize into words and sentences
    words = word_tokenize(text)
    sentences = sent_tokenize(text)
    
    word_count = len(words)
    sentence_count = len(sentences)
    
    # Average word length
    avg_word_length = sum(len(word) for word in words) / word_count if word_count > 0 else 0
    
    # Average sentence length
    avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0
    
    return {
        'char_count': char_count,
        'word_count': word_count,
        'sentence_count': sentence_count,
        'avg_word_length': round(avg_word_length, 2),
        'avg_sentence_length': round(avg_sentence_length, 2),
        'unique_words': len(set(words))
    }


# Demonstration and examples
if __name__ == "__main__":
    print("TEXT PREPROCESSING FOR NLP - DEMONSTRATION\n" + "="*70)
    
    # Sample texts
    sample_text = """
    Natural Language Processing (NLP) is a fascinating field of artificial intelligence!
    It helps computers understand and process human language. For more info, visit http://example.com
    or email us at contact@example.com. In 2024, we processed over 1 million documents.
    """
    
    print("\nORIGINAL TEXT:")
    print("-" * 70)
    print(sample_text.strip())
    
    # Example 1: Basic preprocessing
    print("\n\nEXAMPLE 1: Basic Preprocessing")
    print("-" * 70)
    cleaned = preprocess_text(sample_text)
    print(f"Cleaned: {cleaned[:100]}...")
    
    # Example 2: Keep stopwords
    print("\n\nEXAMPLE 2: Keep Stopwords")
    print("-" * 70)
    cleaned_with_stopwords = preprocess_text(sample_text, remove_stopwords=False)
    print(f"With stopwords: {cleaned_with_stopwords[:100]}...")
    
    # Example 3: Advanced preprocessing
    print("\n\nEXAMPLE 3: Advanced Preprocessing")
    print("-" * 70)
    advanced = preprocess_text_advanced(
        sample_text,
        remove_stopwords=True,
        remove_numbers=True,
        min_token_length=3
    )
    print(f"Advanced: {advanced[:100]}...")
    
    # Example 4: Get tokens
    print("\n\nEXAMPLE 4: Get Tokens")
    print("-" * 70)
    tokens = get_tokens(sample_text)
    print(f"Tokens: {tokens[:10]}...")
    print(f"Total tokens: {len(tokens)}")
    
    # Example 5: Sentence preprocessing
    print("\n\nEXAMPLE 5: Sentence-Level Preprocessing")
    print("-" * 70)
    sentences = preprocess_sentences(sample_text)
    for i, sent in enumerate(sentences, 1):
        print(f"Sentence {i}: {sent}")
    
    # Example 6: Text statistics
    print("\n\nEXAMPLE 6: Text Statistics")
    print("-" * 70)
    stats = text_statistics(sample_text)
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # Example 7: Specific cleaning functions
    print("\n\nEXAMPLE 7: Specific Cleaning Functions")
    print("-" * 70)
    test_text = "Visit http://example.com or email test@example.com. This costs $500!"
    print(f"Original: {test_text}")
    print(f"Remove URLs: {remove_urls(test_text)}")
    print(f"Remove emails: {remove_emails(test_text)}")
    print(f"Remove special chars: {remove_special_characters(test_text)}")
    print(f"Remove numbers: {remove_numbers(test_text)}")
    
    print("\n" + "="*70)
    print("Demonstration completed!")
