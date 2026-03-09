"""
Comprehensive examples and tests for text preprocessing functions.
"""

from text_preprocessing import (
    preprocess_text,
    preprocess_text_advanced,
    get_tokens,
    preprocess_sentences,
    get_stopwords,
    remove_urls,
    remove_emails,
    remove_special_characters,
    remove_numbers,
    normalize_whitespace,
    text_statistics,
    remove_extra_whitespace
)


def example_1_basic_preprocessing():
    """Example 1: Basic text preprocessing."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Text Preprocessing")
    print("="*70)
    
    texts = [
        "Hello, World! This is NLP.",
        "Machine Learning is AWESOME!!!",
        "Python Programming Language.",
    ]
    
    print("\nOriginal texts:")
    for text in texts:
        print(f"  • {text}")
    
    print("\nPreprocessed texts:")
    for text in texts:
        cleaned = preprocess_text(text)
        print(f"  • {cleaned}")


def example_2_stopwords():
    """Example 2: Understanding stopwords."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Stopwords - With vs Without")
    print("="*70)
    
    text = "The quick brown fox jumps over the lazy dog"
    
    print(f"\nOriginal: {text}")
    
    # Without stopword removal
    cleaned_with = preprocess_text(text, remove_stopwords=False)
    print(f"With stopwords: {cleaned_with}")
    
    # With stopword removal
    cleaned_without = preprocess_text(text, remove_stopwords=True)
    print(f"Without stopwords: {cleaned_without}")
    
    # Show the stopwords
    print(f"\nStopwords removed: the, over")
    
    # Full stopwords list
    stopwords = get_stopwords()
    print(f"Total English stopwords: {len(stopwords)}")
    print(f"Sample: {list(stopwords)[:10]}")


def example_3_advanced_preprocessing():
    """Example 3: Advanced preprocessing options."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Advanced Preprocessing Options")
    print("="*70)
    
    text = "In 2024, Python 3.12 was released! Cost: $500"
    
    print(f"\nOriginal: {text}")
    
    # Option 1: Remove numbers
    option1 = preprocess_text_advanced(text, remove_numbers=True)
    print(f"Remove numbers: {option1}")
    
    # Option 2: Minimum token length
    option2 = preprocess_text_advanced(text, min_token_length=3)
    print(f"Min length 3: {option2}")
    
    # Option 3: Remove stopwords and numbers
    option3 = preprocess_text_advanced(
        text,
        remove_stopwords=True,
        remove_numbers=True,
        min_token_length=2
    )
    print(f"All options: {option3}")


def example_4_tokenization():
    """Example 4: Tokenization."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Tokenization")
    print("="*70)
    
    text = "Natural Language Processing! It's awesome. Visit http://example.com"
    
    print(f"\nOriginal: {text}")
    
    # Get tokens with stopwords removed
    tokens_no_stop = get_tokens(text, remove_stopwords=True)
    print(f"\nTokens (no stopwords): {tokens_no_stop}")
    print(f"Count: {len(tokens_no_stop)}")
    
    # Get tokens with stopwords
    tokens_with_stop = get_tokens(text, remove_stopwords=False)
    print(f"\nTokens (with stopwords): {tokens_with_stop}")
    print(f"Count: {len(tokens_with_stop)}")


def example_5_sentence_processing():
    """Example 5: Sentence-level preprocessing."""
    print("\n" + "="*70)
    print("EXAMPLE 5: Sentence-Level Preprocessing")
    print("="*70)
    
    text = """
    Natural Language Processing is fascinating. 
    It helps computers understand language! 
    We use it every day.
    """
    
    print(f"Original text:\n{text}")
    
    # Preprocess at sentence level
    sentences = preprocess_sentences(text)
    
    print(f"Preprocessed sentences ({len(sentences)} total):")
    for i, sent in enumerate(sentences, 1):
        print(f"  {i}. {sent}")


def example_6_url_and_email_removal():
    """Example 6: Remove URLs and emails."""
    print("\n" + "="*70)
    print("EXAMPLE 6: Remove URLs and Emails")
    print("="*70)
    
    text = """
    Check out http://example.com or https://test.org for more.
    Contact us at support@example.com or sales@business.com
    Visit our website today!
    """
    
    print("Original text:")
    print(text)
    
    # Remove URLs
    no_urls = remove_urls(text)
    print("\nAfter removing URLs:")
    print(no_urls)
    
    # Remove emails
    no_emails = remove_emails(text)
    print("\nAfter removing emails:")
    print(no_emails)


def example_7_special_characters():
    """Example 7: Remove special characters."""
    print("\n" + "="*70)
    print("EXAMPLE 7: Remove Special Characters")
    print("="*70)
    
    texts = [
        "Hello@World#2024!",
        "Price: $99.99",
        "Email: john+doe@example.com",
        "Code: function() { return true; }",
    ]
    
    print("Original vs Cleaned:")
    for text in texts:
        cleaned = remove_special_characters(text)
        print(f"  {text:40} → {cleaned}")


def example_8_full_pipeline():
    """Example 8: Complete preprocessing pipeline."""
    print("\n" + "="*70)
    print("EXAMPLE 8: Complete Preprocessing Pipeline")
    print("="*70)
    
    raw_text = """
    ATTENTION: Visit http://example.com NOW!!!
    Cost is just $99.99 in 2024.
    Contact: john@example.com
    Python 3.12 is AMAZING!!!
    """
    
    print("Step 1: Original text")
    print(raw_text)
    
    # Remove URLs and emails
    step2 = remove_urls(raw_text)
    step2 = remove_emails(step2)
    print("Step 2: After removing URLs and emails")
    print(step2)
    
    # Remove numbers
    step3 = remove_numbers(step2)
    print("Step 3: After removing numbers")
    print(step3)
    
    # Preprocess (lowercase, punctuation, stopwords, tokenize)
    step4 = preprocess_text(step3)
    print("Step 4: After preprocessing (lowercase, punctuation, stopwords)")
    print(step4)


def example_9_text_statistics():
    """Example 9: Text statistics."""
    print("\n" + "="*70)
    print("EXAMPLE 9: Text Statistics")
    print("="*70)
    
    texts = {
        "Short": "Hello world!",
        "Medium": "Natural Language Processing is a field of AI that focuses on text and speech.",
        "Long": """
        Natural Language Processing (NLP) is a subfield of linguistics, computer science, 
        and artificial intelligence concerned with the interactions between computers and human language. 
        NLP is used to apply machine learning algorithms to text and speech. Some researchers define NLP broadly 
        to include document understanding. These sentences have been split to allow for better readability.
        """
    }
    
    for name, text in texts.items():
        stats = text_statistics(text)
        print(f"\n{name} Text Statistics:")
        print(f"  Characters: {stats['char_count']}")
        print(f"  Words: {stats['word_count']}")
        print(f"  Sentences: {stats['sentence_count']}")
        print(f"  Unique words: {stats['unique_words']}")
        print(f"  Avg word length: {stats['avg_word_length']}")
        print(f"  Avg sentence length: {stats['avg_sentence_length']} words")


def example_10_preprocessing_comparison():
    """Example 10: Compare different preprocessing approaches."""
    print("\n" + "="*70)
    print("EXAMPLE 10: Preprocessing Comparison")
    print("="*70)
    
    text = "In 2024, we earned $5 MILLION! Join us at http://company.com or email hr@company.com"
    
    print(f"Original text:\n{text}\n")
    
    # Approach 1: Remove stopwords only
    app1 = preprocess_text(text, remove_stopwords=True)
    print(f"Approach 1 - Basic preprocessing:\n{app1}\n")
    
    # Approach 2: Remove stopwords + numbers
    app2 = preprocess_text_advanced(text, remove_stopwords=True, remove_numbers=True)
    print(f"Approach 2 - Remove stopwords + numbers:\n{app2}\n")
    
    # Approach 3: Full preprocessing
    step1 = remove_urls(text)
    step2 = remove_emails(step1)
    step3 = remove_numbers(step2)
    app3 = preprocess_text(step3, remove_stopwords=True)
    print(f"Approach 3 - Full preprocessing:\n{app3}\n")


def example_11_batch_processing():
    """Example 11: Batch processing multiple texts."""
    print("\n" + "="*70)
    print("EXAMPLE 11: Batch Processing")
    print("="*70)
    
    documents = [
        "Machine Learning is transforming technology.",
        "Deep Learning enables advanced AI systems.",
        "Natural Language Processing processes text data.",
        "Computer Vision interprets visual information.",
    ]
    
    print("Original documents:")
    for i, doc in enumerate(documents, 1):
        print(f"  {i}. {doc}")
    
    print("\nPreprocessed tokens:")
    for i, doc in enumerate(documents, 1):
        tokens = get_tokens(doc)
        print(f"  {i}. {tokens}")
    
    print("\nDocument statistics:")
    print(f"{'Document':<35} {'Words':<8} {'Unique':<8}")
    print("-" * 51)
    for i, doc in enumerate(documents, 1):
        stats = text_statistics(doc)
        display_name = f"Doc {i}"
        print(f"{display_name:<35} {stats['word_count']:<8} {stats['unique_words']:<8}")


def example_12_real_world_resume():
    """Example 12: Real-world resume text preprocessing."""
    print("\n" + "="*70)
    print("EXAMPLE 12: Real-World Resume Text Processing")
    print("="*70)
    
    resume_text = """
    JOHN DOE
    Email: john.doe@example.com | Phone: +1-555-1234
    
    SUMMARY
    Experienced Python Developer with 5+ years of experience.
    Expertise in Machine Learning, Data Analysis, and Web Development.
    Visit my portfolio at http://johndoe.com
    
    SKILLS
    Python, Django, Flask, Machine Learning (TensorFlow, scikit-learn)
    SQL, MongoDB, PostgreSQL
    AWS (EC2, S3), Docker, Kubernetes
    """
    
    print("Original resume snippet:")
    print(resume_text[:200] + "...\n")
    
    # Step 1: Remove URLs and emails
    step1 = remove_urls(resume_text)
    step1 = remove_emails(step1)
    
    # Step 2: Remove special characters
    step2 = remove_special_characters(step1, keep_chars="-,")
    
    # Step 3: Preprocess
    step3 = preprocess_text_advanced(
        step2,
        remove_stopwords=True,
        remove_numbers=False,
        min_token_length=2
    )
    
    print("Processed resume text (first 200 chars):")
    print(step3[:200] + "...\n")
    
    # Get extractable keywords
    tokens = get_tokens(resume_text)
    tech_skills = [t for t in tokens if len(t) > 2]
    print(f"Extracted keywords ({len(tech_skills)}):")
    print(f"{', '.join(tech_skills[:15])}")


def main():
    """Run all examples."""
    
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  TEXT PREPROCESSING FOR NLP - COMPLETE GUIDE".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    examples = [
        example_1_basic_preprocessing,
        example_2_stopwords,
        example_3_advanced_preprocessing,
        example_4_tokenization,
        example_5_sentence_processing,
        example_6_url_and_email_removal,
        example_7_special_characters,
        example_8_full_pipeline,
        example_9_text_statistics,
        example_10_preprocessing_comparison,
        example_11_batch_processing,
        example_12_real_world_resume,
    ]
    
    for example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"\nError in {example_func.__name__}: {e}")
    
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  All examples completed!".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70 + "\n")


if __name__ == "__main__":
    main()
