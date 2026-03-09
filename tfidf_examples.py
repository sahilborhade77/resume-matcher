"""
Comprehensive examples and demonstrations for TF-IDF vectorization.
"""

import numpy as np
from tfidf_vectorization import (
    create_tfidf_vectors,
    resume_job_tfidf,
    tfidf_vectors_batch,
    get_top_features,
    compare_documents,
    calculate_document_similarity_matrix,
    get_tfidf_dataframe,
    get_vectorizer_info,
    apply_vectorizer_to_new_text,
    get_term_frequency,
    cosine_similarity_percentage,
)


def example_1_basic_vectorization():
    """Example 1: Basic text to TF-IDF vectors."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Text to TF-IDF Vectors")
    print("="*70)
    
    texts = [
        "Python is a powerful programming language",
        "Java is widely used for enterprise applications",
        "Python and Java are popular languages"
    ]
    
    print("Input texts:")
    for i, text in enumerate(texts, 1):
        print(f"  {i}. {text}")
    
    # Create TF-IDF vectors
    matrix, vectorizer = create_tfidf_vectors(texts)
    
    print(f"\nTF-IDF Matrix Shape: {matrix.shape}")
    print(f"Number of features (vocabulary size): {len(vectorizer.get_feature_names_out())}")
    
    # Show feature names
    features = vectorizer.get_feature_names_out()
    print(f"\nFeatures: {list(features)}")


def example_2_resume_job_matching():
    """Example 2: Resume and Job Description TF-IDF matching."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Resume and Job Description Matching")
    print("="*70)
    
    resume = """
    Senior Software Engineer with 8 years of experience.
    Expert in Python, Django, Flask, FastAPI.
    Proficient in PostgreSQL, MongoDB, Redis.
    AWS, Docker, Kubernetes, CI/CD pipelines.
    Strong background in microservices architecture.
    """
    
    job = """
    Job Title: Senior Backend Developer
    We are seeking a Senior Backend Developer.
    Required Skills:
    - Python with Django or Flask
    - PostgreSQL or MongoDB
    - Docker and Kubernetes
    - AWS or Google Cloud
    - Experience with REST APIs
    - Agile methodology
    """
    
    print("RESUME:")
    print(resume.strip()[:100] + "...")
    print("\nJOB DESCRIPTION:")
    print(job.strip()[:100] + "...")
    
    result = resume_job_tfidf(resume, job)
    
    print(f"\nTF-IDF Analysis:")
    print(f"  - Matrix shape: {result['matrix'].shape}")
    print(f"  - Total features: {result['n_features']}")
    print(f"  - Cosine Similarity: {result['similarity']:.4f}")
    # also demonstrate percentage version
    percent = cosine_similarity_percentage(result['resume_vector'], result['job_vector'])
    print(f"  - Cosine Similarity (percent): {percent:.2f}%")
    
    print(f"\nTop Resume Keywords:")
    top_resume = get_top_features(result['resume_vector'], result['feature_names'], 8)
    for i, (feature, score) in enumerate(top_resume, 1):
        print(f"  {i}. {feature}: {score:.4f}")
    
    print(f"\nTop Job Keywords:")
    top_job = get_top_features(result['job_vector'], result['feature_names'], 8)
    for i, (feature, score) in enumerate(top_job, 1):
        print(f"  {i}. {feature}: {score:.4f}")


def example_3_batch_processing():
    """Example 3: Batch processing multiple documents."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Batch Processing Multiple Resumes")
    print("="*70)
    
    resumes = {
        'Alice': "Python developer with Django and PostgreSQL experience",
        'Bob': "Java developer with Spring Boot and MySQL expertise",
        'Charlie': "Full-stack developer: Python, JavaScript, React, Django",
    }
    
    job = "Python Backend Developer - Django, PostgreSQL required"
    
    print("Candidates:")
    for name, resume in resumes.items():
        print(f"  {name}: {resume}")
    
    print(f"\nJob: {job}")
    
    # Calculate similarity for each candidate
    print("\nMatching Results:")
    matches = []
    for name, resume in resumes.items():
        result = resume_job_tfidf(resume, job)
        matches.append((name, result['similarity']))
    
    # Sort by similarity
    matches.sort(key=lambda x: x[1], reverse=True)
    
    for rank, (name, similarity) in enumerate(matches, 1):
        print(f"  {rank}. {name}: {similarity:.4f} ({similarity*100:.2f}%)")


def example_4_similarity_matrix():
    """Example 4: Document similarity matrix."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Document Similarity Matrix")
    print("="*70)
    
    documents = {
        'Doc1': "Machine learning and deep learning",
        'Doc2': "Artificial intelligence and neural networks",
        'Doc3': "Web development and frontend design",
        'Doc4': "Python and machine learning libraries",
    }
    
    print("Documents:")
    for name, content in documents.items():
        print(f"  {name}: {content}")
    
    texts = list(documents.values())
    names = list(documents.keys())
    
    # Calculate similarity matrix
    similarity_matrix = calculate_document_similarity_matrix(texts)
    
    print("\nSimilarity Matrix:")
    print("       ", end="")
    for name in names:
        print(f"{name:8}", end="")
    print()
    
    for i, name1 in enumerate(names):
        print(f"{name1:6}", end="")
        for j, name2 in enumerate(names):
            print(f"{similarity_matrix[i,j]:8.4f}", end="")
        print()


def example_5_tfidf_dataframe():
    """Example 5: TF-IDF as DataFrame."""
    print("\n" + "="*70)
    print("EXAMPLE 5: TF-IDF DataFrame Representation")
    print("="*70)
    
    documents = [
        "Python Django REST API",
        "Python Flask microservices",
        "Java Spring Boot API",
    ]
    
    doc_names = ["Resume1", "Resume2", "JobDesc"]
    
    print("Documents:")
    for name, doc in zip(doc_names, documents):
        print(f"  {name}: {doc}")
    
    # Create DataFrame
    df = get_tfidf_dataframe(documents, doc_names=doc_names, top_features=6)
    
    print("\nTF-IDF DataFrame (top 6 features):")
    print(df.round(4))
    
    print("\nDataFrame Info:")
    print(f"  - Shape: {df.shape}")
    print(f"  - Terms: {list(df.columns)}")


def example_6_top_features():
    """Example 6: Extract and analyze top features."""
    print("\n" + "="*70)
    print("EXAMPLE 6: Top Features Analysis")
    print("="*70)
    
    resume_text = """
    Data Scientist with 5+ years experience.
    Expertise: Python, Pandas, NumPy, Scikit-learn, TensorFlow.
    Strong in machine learning, deep learning, NLP.
    Statistics and probability background.
    """
    
    job_text = """
    Data Science Position
    Required: Python, Machine Learning, Statistics
    Experience with Pandas, NumPy, Scikit-learn
    ML model development and deployment
    """
    
    result = resume_job_tfidf(resume_text, job_text)
    
    print("RESUME Top Features:")
    resume_features = get_top_features(result['resume_vector'], 
                                       result['feature_names'], 
                                       top_n=8)
    for i, (feature, score) in enumerate(resume_features, 1):
        print(f"  {i:2}. {feature:20} {score:.4f}")
    
    print("\nJOB Top Features:")
    job_features = get_top_features(result['job_vector'], 
                                    result['feature_names'], 
                                    top_n=8)
    for i, (feature, score) in enumerate(job_features, 1):
        print(f"  {i:2}. {feature:20} {score:.4f}")
    
    # Find common features
    resume_set = set(f[0] for f in resume_features)
    job_set = set(f[0] for f in job_features)
    common = resume_set & job_set
    
    print(f"\nCommon Top Features: {common}")


def example_7_term_frequency():
    """Example 7: Find term frequency across documents."""
    print("\n" + "="*70)
    print("EXAMPLE 7: Term Frequency Analysis")
    print("="*70)
    
    documents = [
        "Python programming and machine learning",
        "Python web development with Django",
        "Java programming and enterprise development",
        "C++ systems programming",
    ]
    
    print("Documents:")
    for i, doc in enumerate(documents, 1):
        print(f"  {i}. {doc}")
    
    # Check frequency of specific terms
    terms = ["python", "programming", "django", "machine"]
    
    print("\nTerm Frequency (TF-IDF scores across documents):")
    for term in terms:
        scores = get_term_frequency(documents, term)
        print(f"\n  '{term}':")
        if scores:
            for doc_idx, score in sorted(scores.items()):
                print(f"    Doc {doc_idx + 1}: {score:.4f}")
        else:
            print("    Not found in documents")


def example_8_custom_parameters():
    """Example 8: Custom TfidfVectorizer parameters."""
    print("\n" + "="*70)
    print("EXAMPLE 8: Custom TfidfVectorizer Parameters")
    print("="*70)
    
    texts = [
        "machine learning models and algorithms",
        "deep learning neural networks",
        "data science and statistics",
        "machine learning pipeline development",
    ]
    
    print("Documents:")
    for i, text in enumerate(texts, 1):
        print(f"  {i}. {text}")
    
    # Configuration 1: Default
    print("\n1. DEFAULT Configuration (unigrams):")
    matrix1, vec1 = create_tfidf_vectors(texts)
    print(f"   Features: {len(vec1.get_feature_names_out())}")
    print(f"   Matrix shape: {matrix1.shape}")
    
    # Configuration 2: Bigrams
    print("\n2. BIGRAMS Configuration (ngram_range=(2, 2)):")
    matrix2, vec2 = create_tfidf_vectors(texts, ngram_range=(2, 2))
    print(f"   Features: {len(vec2.get_feature_names_out())}")
    print(f"   Matrix shape: {matrix2.shape}")
    print(f"   Sample features: {list(vec2.get_feature_names_out())[:5]}")
    
    # Configuration 3: Unigrams + Bigrams
    print("\n3. HYBRID Configuration (ngram_range=(1, 2)):")
    matrix3, vec3 = create_tfidf_vectors(texts, ngram_range=(1, 2))
    print(f"   Features: {len(vec3.get_feature_names_out())}")
    print(f"   Matrix shape: {matrix3.shape}")
    
    # Configuration 4: Limited features
    print("\n4. LIMITED Features (max_features=8):")
    matrix4, vec4 = create_tfidf_vectors(texts, max_features=8)
    print(f"   Features: {len(vec4.get_feature_names_out())}")
    print(f"   Features selected: {list(vec4.get_feature_names_out())}")


def example_9_vectorizer_info():
    """Example 9: Vectorizer information and inspection."""
    print("\n" + "="*70)
    print("EXAMPLE 9: Vectorizer Information")
    print("="*70)
    
    texts = ["Python machine learning", "Java enterprise", "Python web development"]
    matrix, vectorizer = create_tfidf_vectors(texts, max_features=50)
    
    info = get_vectorizer_info(vectorizer)
    
    print("Vectorizer Configuration:")
    print(f"  - Vocabulary size: {info['vocab_size']}")
    print(f"  - N-gram range: {info['ngram_range']}")
    print(f"  - Min document frequency: {info['min_df']}")
    print(f"  - Max document frequency: {info['max_df']}")
    print(f"  - Normalization: {info['norm']}")
    print(f"  - Use IDF: {info['use_idf']}")
    print(f"  - Max features: {info['max_features']}")
    print(f"\nFeature Names: {', '.join(info['feature_names'][:10])}...")


def example_10_apply_vectorizer():
    """Example 10: Apply existing vectorizer to new text."""
    print("\n" + "="*70)
    print("EXAMPLE 10: Apply Vectorizer to New Text")
    print("="*70)
    
    # Train on existing texts
    training_texts = [
        "Python Django web development",
        "Python machine learning",
        "Java enterprise applications",
    ]
    
    print("Training texts:")
    for i, text in enumerate(training_texts, 1):
        print(f"  {i}. {text}")
    
    matrix, vectorizer = create_tfidf_vectors(training_texts)
    print(f"\nVectorizer trained on {len(training_texts)} documents")
    print(f"Vocabulary size: {len(vectorizer.get_feature_names_out())}")
    
    # Apply to new text
    new_text = "Python development and programming"
    new_vector = apply_vectorizer_to_new_text(new_text, vectorizer)
    
    print(f"\nNew text: '{new_text}'")
    print(f"Vector shape: {new_vector.shape}")
    
    # Get top features from new text
    top_features = get_top_features(new_vector, vectorizer.get_feature_names_out())
    print(f"\nTop features in new text:")
    for feature, score in top_features:
        print(f"  {feature}: {score:.4f}")


def example_11_comparison_detailed():
    """Example 11: Detailed document comparison."""
    print("\n" + "="*70)
    print("EXAMPLE 11: Detailed Document Comparison")
    print("="*70)
    
    doc1 = """
    Software Engineer with expertise in Python and cloud technologies.
    Experience: AWS, Docker, Kubernetes, microservices architecture.
    """
    
    doc2 = """
    Senior Cloud Architect position.
    Required: AWS, Kubernetes, Docker, Python scripting.
    """
    
    print("DOCUMENT 1:")
    print(doc1.strip())
    print("\nDOCUMENT 2:")
    print(doc2.strip())
    
    comparison = compare_documents(doc1, doc2)
    
    print(f"\nSimilarity Score: {comparison['similarity']:.4f} ({comparison['similarity']*100:.2f}%)")
    
    print("\nTop Features in Document 1:")
    for i, (feature, score) in enumerate(comparison['doc1_top_features'][:5], 1):
        print(f"  {i}. {feature}: {score:.4f}")
    
    print("\nTop Features in Document 2:")
    for i, (feature, score) in enumerate(comparison['doc2_top_features'][:5], 1):
        print(f"  {i}. {feature}: {score:.4f}")


def main():
    """Run all examples."""
    
    print("\n" + "="*70)
    print("TF-IDF VECTORIZATION - COMPREHENSIVE GUIDE".center(70))
    print("="*70)
    
    examples = [
        example_1_basic_vectorization,
        example_2_resume_job_matching,
        example_3_batch_processing,
        example_4_similarity_matrix,
        example_5_tfidf_dataframe,
        example_6_top_features,
        example_7_term_frequency,
        example_8_custom_parameters,
        example_9_vectorizer_info,
        example_10_apply_vectorizer,
        example_11_comparison_detailed,
    ]
    
    for example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"\nError in {example_func.__name__}: {e}")
    
    print("\n" + "="*70)
    print("All examples completed!".center(70))
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
