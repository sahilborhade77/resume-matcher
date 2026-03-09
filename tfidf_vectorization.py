"""
TF-IDF Vectorization module for NLP tasks.
Converts text documents into TF-IDF vectors using scikit-learn.
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import Tuple, List, Dict, Union
import pandas as pd


def create_tfidf_vectors(texts: List[str], **kwargs) -> Tuple[np.ndarray, TfidfVectorizer]:
    """
    Convert a list of texts into TF-IDF vectors.
    
    This function takes a list of text documents and converts them into
    TF-IDF (Term Frequency-Inverse Document Frequency) vectors using
    scikit-learn's TfidfVectorizer.
    
    Args:
        texts (list): List of text strings to vectorize.
        **kwargs: Additional arguments to pass to TfidfVectorizer:
            - max_features (int): Maximum number of features (default: 1000)
            - min_df (int): Minimum document frequency (default: 1)
            - max_df (float): Maximum document frequency (default: 1.0)
            - ngram_range (tuple): N-gram range (default: (1, 1))
            - sublinear_tf (bool): Apply sublinear TF scaling (default: False)
            - use_idf (bool): Enable inverse document frequency (default: True)
            - norm (str): Norm used to normalize term vectors (default: 'l2')
            - lowercase (bool): Convert to lowercase (default: True)
            - stop_words (str): Stop words to remove (default: None)
    
    Returns:
        tuple: (tfidf_matrix, vectorizer)
            - tfidf_matrix (np.ndarray): Sparse matrix of shape (n_docs, n_features)
            - vectorizer (TfidfVectorizer): Fitted vectorizer object
    
    Examples:
        >>> texts = ["Python is great", "Java is powerful"]
        >>> matrix, vectorizer = create_tfidf_vectors(texts)
        >>> print(matrix.shape)
        (2, 4)
        
        >>> # Get feature names
        >>> features = vectorizer.get_feature_names_out()
        >>> print(features)
        ['great' 'is' 'java' 'powerful' 'python']
    """
    
    if not texts or len(texts) == 0:
        raise ValueError("texts list cannot be empty")
    
    if any(not isinstance(text, str) for text in texts):
        raise ValueError("All elements in texts must be strings")
    
    # Set default parameters
    default_params = {
        'max_features': 1000,
        'min_df': 1,
        'max_df': 1.0,
        'ngram_range': (1, 1),
        'sublinear_tf': False,
        'use_idf': True,
        'norm': 'l2',
        'lowercase': True,
        'stop_words': None,
    }
    
    # Update with provided kwargs
    tfidf_params = {**default_params, **kwargs}
    
    # Create and fit vectorizer
    vectorizer = TfidfVectorizer(**tfidf_params)
    tfidf_matrix = vectorizer.fit_transform(texts)
    
    return tfidf_matrix, vectorizer


def resume_job_tfidf(resume_text: str, job_description_text: str, **kwargs) -> Dict:
    """
    Convert resume and job description into TF-IDF vectors for matching.
    
    This is the main function for creating TF-IDF vectors from a resume
    and job description to compare them.
    
    Args:
        resume_text (str): The resume text.
        job_description_text (str): The job description text.
        **kwargs: Additional TfidfVectorizer parameters (see create_tfidf_vectors).
    
    Returns:
        dict: Dictionary containing:
            - 'matrix': TF-IDF matrix (shape: 2 x n_features)
            - 'resume_vector': Resume TF-IDF vector
            - 'job_vector': Job TF-IDF vector
            - 'vectorizer': Fitted TfidfVectorizer object
            - 'feature_names': Array of feature names
            - 'n_features': Number of features
            - 'similarity': Cosine similarity between vectors
    
    Examples:
        >>> resume = "5 years Python experience, Django, PostgreSQL"
        >>> job = "Required: Python, Flask, MongoDB"
        >>> result = resume_job_tfidf(resume, job)
        >>> print(f"Similarity: {result['similarity']:.4f}")
        "Similarity: 0.4567"
        >>> print(f"Features: {result['n_features']}")
        "Features: 7"
    """
    
    if not resume_text or not isinstance(resume_text, str):
        raise ValueError("resume_text must be a non-empty string")
    
    if not job_description_text or not isinstance(job_description_text, str):
        raise ValueError("job_description_text must be a non-empty string")
    
    # Create TF-IDF vectors
    texts = [resume_text, job_description_text]
    tfidf_matrix, vectorizer = create_tfidf_vectors(texts, **kwargs)
    
    # Extract individual vectors
    resume_vector = tfidf_matrix[0:1]
    job_vector = tfidf_matrix[1:2]
    
    # Calculate similarity
    similarity = cosine_similarity(resume_vector, job_vector)[0][0]
    
    # Get feature names
    feature_names = vectorizer.get_feature_names_out()
    
    return {
        'matrix': tfidf_matrix,
        'resume_vector': resume_vector,
        'job_vector': job_vector,
        'vectorizer': vectorizer,
        'feature_names': feature_names,
        'n_features': len(feature_names),
        'similarity': float(similarity),
    }


def cosine_similarity_percentage(resume_vector, job_vector) -> float:
    """Compute cosine similarity between two TF-IDF vectors as a percentage.

    This helper accepts two vectors (each should be a 1xN sparse or dense
    matrix resulting from a fitted :class:`TfidfVectorizer`). It uses
    ``sklearn.metrics.pairwise.cosine_similarity`` internally.

    Args:
        resume_vector: TF-IDF vector for the resume (shape 1 x n_features).
        job_vector: TF-IDF vector for the job description (shape 1 x n_features).

    Returns:
        float: Similarity score expressed as a percentage (0.0 - 100.0).

    Example:
        >>> from tfidf_vectorization import create_tfidf_vectors, \
                cosine_similarity_percentage
        >>> texts = ["Python developer", "Looking for Python dev"]
        >>> matrix, vec = create_tfidf_vectors(texts)
        >>> res_vec = matrix[0:1]
        >>> job_vec = matrix[1:2]
        >>> cosine_similarity_percentage(res_vec, job_vec)
        76.34
    """
    if resume_vector is None or job_vector is None:
        raise ValueError("Both vectors must be provided")
    if resume_vector.shape[1] != job_vector.shape[1]:
        raise ValueError("Vectors must have the same number of features")

    score = cosine_similarity(resume_vector, job_vector)[0][0]
    return float(score * 100)


def tfidf_vectors_batch(texts: List[str], **kwargs) -> Dict:
    """
    Create TF-IDF vectors for multiple texts (batch processing).
    
    Args:
        texts (list): List of text documents.
        **kwargs: Additional TfidfVectorizer parameters.
    
    Returns:
        dict: Dictionary containing:
            - 'matrix': TF-IDF matrix
            - 'vectorizer': Fitted vectorizer
            - 'feature_names': Feature names
            - 'vectors': List of individual vectors for each text
    
    Examples:
        >>> texts = ["Machine Learning", "Deep Learning", "NLP"]
        >>> result = tfidf_vectors_batch(texts)
        >>> print(f"Matrix shape: {result['matrix'].shape}")
        "Matrix shape: (3, 5)"
    """
    
    tfidf_matrix, vectorizer = create_tfidf_vectors(texts, **kwargs)
    feature_names = vectorizer.get_feature_names_out()
    
    # Extract individual vectors
    vectors = [tfidf_matrix[i:i+1] for i in range(len(texts))]
    
    return {
        'matrix': tfidf_matrix,
        'vectorizer': vectorizer,
        'feature_names': feature_names,
        'vectors': vectors,
    }


def get_top_features(tfidf_vector: np.ndarray, feature_names: np.ndarray, 
                     top_n: int = 10) -> List[Tuple[str, float]]:
    """
    Extract top N features from a TF-IDF vector.
    
    Args:
        tfidf_vector (np.ndarray): A single TF-IDF vector (1D or sparse).
        feature_names (np.ndarray): Array of feature names.
        top_n (int): Number of top features to return (default: 10).
    
    Returns:
        list: List of (feature_name, tfidf_score) tuples, sorted by score.
    
    Examples:
        >>> resume = "Python Django PostgreSQL"
        >>> job = "Python Django PostgreSQL MongoDB"
        >>> result = resume_job_tfidf(resume, job)
        >>> top_features = get_top_features(
        ...     result['resume_vector'],
        ...     result['feature_names']
        ... )
        >>> print(top_features)
        [('python', 0.577), ('django', 0.577), ('postgresql', 0.577)]
    """
    
    # Convert sparse matrix to dense if needed
    if hasattr(tfidf_vector, 'toarray'):
        vector_array = tfidf_vector.toarray().flatten()
    else:
        vector_array = tfidf_vector.flatten()
    
    # Get indices sorted by value (descending)
    top_indices = np.argsort(vector_array)[::-1][:top_n]
    
    # Create list of (feature, score) tuples
    top_features = [(feature_names[i], vector_array[i]) for i in top_indices]
    
    # Filter out zero scores
    top_features = [(f, s) for f, s in top_features if s > 0]
    
    return top_features


def compare_documents(doc1: str, doc2: str, **kwargs) -> Dict:
    """
    Compare two documents using TF-IDF vectors.
    
    Args:
        doc1 (str): First document text.
        doc2 (str): Second document text.
        **kwargs: Additional TfidfVectorizer parameters.
    
    Returns:
        dict: Comparison results including similarity and top features.
    
    Examples:
        >>> doc1 = "Machine learning and artificial intelligence"
        >>> doc2 = "Deep learning with neural networks"
        >>> comparison = compare_documents(doc1, doc2)
        >>> print(f"Similarity: {comparison['similarity']:.4f}")
        "Similarity: 0.5234"
    """
    
    result = resume_job_tfidf(doc1, doc2, **kwargs)
    
    doc1_features = get_top_features(result['resume_vector'], result['feature_names'])
    doc2_features = get_top_features(result['job_vector'], result['feature_names'])
    
    return {
        'similarity': result['similarity'],
        'doc1_top_features': doc1_features,
        'doc2_top_features': doc2_features,
        'matrix': result['matrix'],
        'feature_names': result['feature_names'],
        'n_features': result['n_features'],
    }


def calculate_document_similarity_matrix(texts: List[str], **kwargs) -> np.ndarray:
    """
    Calculate similarity matrix for multiple documents.
    
    Creates a matrix where each element (i,j) represents the cosine similarity
    between document i and document j.
    
    Args:
        texts (list): List of text documents.
        **kwargs: Additional TfidfVectorizer parameters.
    
    Returns:
        np.ndarray: Similarity matrix of shape (n_texts, n_texts).
    
    Examples:
        >>> texts = ["Python is great", "Java is powerful", "Ruby is elegant"]
        >>> similarity_matrix = calculate_document_similarity_matrix(texts)
        >>> print(similarity_matrix.shape)
        (3, 3)
        
        >>> # Similarity between first and second document
        >>> print(f"Similarity[0,1]: {similarity_matrix[0,1]:.4f}")
        "Similarity[0,1]: 0.4745"
    """
    
    result = tfidf_vectors_batch(texts, **kwargs)
    tfidf_matrix = result['matrix']
    
    # Calculate cosine similarity matrix
    similarity_matrix = cosine_similarity(tfidf_matrix)
    
    return similarity_matrix


def get_tfidf_dataframe(texts: List[str], doc_names: List[str] = None, 
                        top_features: int = None, **kwargs) -> pd.DataFrame:
    """
    Create a pandas DataFrame from TF-IDF vectors.
    
    Args:
        texts (list): List of text documents.
        doc_names (list): Names for documents (default: Doc1, Doc2, ...).
        top_features (int): Only include top N features (default: None, all).
        **kwargs: Additional TfidfVectorizer parameters.
    
    Returns:
        pd.DataFrame: DataFrame where rows are documents, columns are features.
    
    Examples:
        >>> texts = ["Python Django", "Python Flask", "Ruby Rails"]
        >>> df = get_tfidf_dataframe(texts, doc_names=['Resume', 'Job', 'Other'])
        >>> print(df.shape)
        (3, 5)
    """
    
    result = tfidf_vectors_batch(texts, **kwargs)
    tfidf_matrix = result['matrix']
    feature_names = result['feature_names']
    
    # Convert sparse matrix to dense
    dense_matrix = tfidf_matrix.toarray()
    
    # Create document names if not provided
    if doc_names is None:
        doc_names = [f"Doc{i+1}" for i in range(len(texts))]
    
    # Create DataFrame
    df = pd.DataFrame(dense_matrix, columns=feature_names, index=doc_names)
    
    # Select top features if specified
    if top_features is not None:
        # Get columns with highest variance (most relevant)
        top_cols = df.var(axis=0).nlargest(top_features).index
        df = df[top_cols]
    
    return df


def get_vectorizer_info(vectorizer: TfidfVectorizer) -> Dict:
    """
    Get information about a fitted TfidfVectorizer.
    
    Args:
        vectorizer (TfidfVectorizer): Fitted vectorizer object.
    
    Returns:
        dict: Information about the vectorizer.
    
    Examples:
        >>> texts = ["Python", "Java", "C++"]
        >>> _, vectorizer = create_tfidf_vectors(texts)
        >>> info = get_vectorizer_info(vectorizer)
        >>> print(f"Vocabulary size: {info['vocab_size']}")
        "Vocabulary size: 3"
    """
    
    feature_names = vectorizer.get_feature_names_out()
    
    return {
        'vocab_size': len(feature_names),
        'feature_names': feature_names,
        'params': vectorizer.get_params(),
        'max_features': vectorizer.max_features,
        'ngram_range': vectorizer.ngram_range,
        'min_df': vectorizer.min_df,
        'max_df': vectorizer.max_df,
        'norm': vectorizer.norm,
        'use_idf': vectorizer.use_idf,
    }


def apply_vectorizer_to_new_text(new_text: str, vectorizer: TfidfVectorizer) -> np.ndarray:
    """
    Apply an existing fitted vectorizer to new text.
    
    Useful for transforming new documents using a pre-fitted vectorizer.
    
    Args:
        new_text (str): New text to transform.
        vectorizer (TfidfVectorizer): Already fitted vectorizer.
    
    Returns:
        np.ndarray: TF-IDF vector for the new text.
    
    Examples:
        >>> texts = ["Python Django", "Python Flask"]
        >>> _, vectorizer = create_tfidf_vectors(texts)
        >>> 
        >>> new_text = "Python FastAPI"
        >>> vector = apply_vectorizer_to_new_text(new_text, vectorizer)
        >>> print(vector.shape)
        (1, n_features)
    """
    
    new_vector = vectorizer.transform([new_text])
    return new_vector


def get_term_frequency(texts: List[str], term: str, **kwargs) -> Dict[int, float]:
    """
    Get TF-IDF scores for a specific term across all documents.
    
    Args:
        texts (list): List of documents.
        term (str): Term to search for.
        **kwargs: Additional TfidfVectorizer parameters.
    
    Returns:
        dict: Dictionary mapping document index to TF-IDF score for that term.
    
    Examples:
        >>> texts = ["Python programming", "Python data science", "Java programming"]
        >>> scores = get_term_frequency(texts, "python")
        >>> print(scores)
        {0: 0.577, 1: 0.577, 2: 0.0}
    """
    
    result = tfidf_vectors_batch(texts, **kwargs)
    tfidf_matrix = result['matrix']
    feature_names = result['feature_names']
    
    # Convert sparse matrix to dense
    dense_matrix = tfidf_matrix.toarray()
    
    # Find the term in feature names (case-insensitive)
    term_lower = term.lower()
    term_idx = None
    for idx, feature in enumerate(feature_names):
        if feature.lower() == term_lower:
            term_idx = idx
            break
    
    if term_idx is None:
        return {}
    
    # Get scores for this term across all documents
    scores = {}
    for i in range(len(texts)):
        if dense_matrix[i, term_idx] > 0:
            scores[i] = float(dense_matrix[i, term_idx])
    
    return scores


# Demonstration
if __name__ == "__main__":
    print("TF-IDF VECTORIZATION - DEMONSTRATION\n" + "="*70)
    
    # Example 1: Basic Resume-Job Matching
    print("\nEXAMPLE 1: Resume-Job TF-IDF Vectorization")
    print("-" * 70)
    
    resume = """
    Senior Python Developer with 5 years experience.
    Expertise in Django, Flask, RESTful APIs.
    Proficient in PostgreSQL, MongoDB, Redis.
    AWS certification. Docker and Kubernetes.
    """
    
    job = """
    We are looking for a Python Developer.
    Must have experience with Django and Flask.
    PostgreSQL and MongoDB experience required.
    Docker knowledge is a plus.
    """
    
    result = resume_job_tfidf(resume, job)
    print(f"TF-IDF Matrix Shape: {result['matrix'].shape}")
    print(f"Number of Features: {result['n_features']}")
    print(f"Cosine Similarity: {result['similarity']:.4f}")
    
    print("\nTop Resume Features:")
    top_resume = get_top_features(result['resume_vector'], result['feature_names'], 5)
    for feature, score in top_resume:
        print(f"  {feature}: {score:.4f}")
    
    print("\nTop Job Features:")
    top_job = get_top_features(result['job_vector'], result['feature_names'], 5)
    for feature, score in top_job:
        print(f"  {feature}: {score:.4f}")
    
    # Example 2: Document Comparison
    print("\n\nEXAMPLE 2: Document Comparison")
    print("-" * 70)
    
    doc1 = "Machine learning and artificial intelligence"
    doc2 = "Deep learning and neural networks"
    doc3 = "Web development and frontend"
    
    comparison = compare_documents(doc1, doc2)
    print(f"Doc1: {doc1}")
    print(f"Doc2: {doc2}")
    print(f"Similarity: {comparison['similarity']:.4f}")
    
    # Example 3: Multiple Documents Similarity Matrix
    print("\n\nEXAMPLE 3: Similarity Matrix for Multiple Documents")
    print("-" * 70)
    
    texts = [doc1, doc2, doc3]
    similarity_matrix = calculate_document_similarity_matrix(texts)
    
    print("Similarity Matrix:")
    print(pd.DataFrame(similarity_matrix,
                      index=['ML/AI', 'Deep Learning', 'Web Dev'],
                      columns=['ML/AI', 'Deep Learning', 'Web Dev']).round(4))
    
    print("\nDemo completed!")
