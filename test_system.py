"""
Unit and integration tests for the Resume Matching System.
"""

import unittest
import os
from text_processor import TextProcessor
from skill_extractor import SkillExtractor
from resume_matcher import ResumeMatcher


class TestTextProcessor(unittest.TestCase):
    """Test cases for TextProcessor."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = TextProcessor()
    
    def test_lowercase(self):
        """Test text lowercasing."""
        text = "Hello WORLD"
        result = self.processor.lowercase(text)
        self.assertEqual(result, "hello world")
    
    def test_remove_punctuation(self):
        """Test punctuation removal."""
        text = "Hello, world! How are you?"
        result = self.processor.remove_punctuation(text)
        self.assertEqual(result, "Hello world How are you")
    
    def test_remove_extra_whitespace(self):
        """Test extra whitespace removal."""
        text = "Hello    world    test"
        result = self.processor.remove_extra_whitespace(text)
        self.assertEqual(result, "Hello world test")
    
    def test_remove_urls(self):
        """Test URL removal."""
        text = "Visit http://example.com or https://test.org for more"
        result = self.processor.remove_urls(text)
        self.assertNotIn("http", result)
    
    def test_remove_emails(self):
        """Test email removal."""
        text = "Contact me at john@example.com for details"
        result = self.processor.remove_emails(text)
        self.assertNotIn("@", result)
    
    def test_clean_text(self):
        """Test full text cleaning pipeline."""
        text = "HELLO, world! Visit http://example.com or email john@example.com"
        result = self.processor.clean_text(text)
        # Should be lowercase, no punctuation, no URLs, no emails
        self.assertTrue(result.islower() or not any(c.isupper() for c in result))


class TestSkillExtractor(unittest.TestCase):
    """Test cases for SkillExtractor."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.extractor = SkillExtractor()
    
    def test_extract_skills(self):
        """Test skill extraction."""
        text = "I have experience with Python, Django, and PostgreSQL"
        skills = self.extractor.extract_skills(text)
        self.assertIn('python', skills)
        self.assertIn('django', skills)
    
    def test_find_missing_skills(self):
        """Test missing skills identification."""
        resume = "I know Python and JavaScript"
        job = "We need Python, Java, and C++"
        analysis = self.extractor.find_missing_skills(resume, job)
        
        self.assertIn('python', analysis['matching_skills'])
        self.assertIn('java', analysis['missing_skills'])
        self.assertIn('c++', analysis['missing_skills'])


class TestResumeMatcher(unittest.TestCase):
    """Test cases for ResumeMatcher."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.matcher = ResumeMatcher()
    
    def test_similarity_same_text(self):
        """Test that identical texts have high similarity."""
        text = "Python Django REST API microservices"
        score = self.matcher.calculate_similarity(text, text)
        self.assertEqual(score, 1.0)
    
    def test_similarity_different_text(self):
        """Test that different texts have different similarity."""
        text1 = "Python programming language"
        text2 = "Cooking and recipes"
        score = self.matcher.calculate_similarity(text1, text2)
        self.assertLess(score, 0.5)
    
    def test_match_resume_to_job(self):
        """Test complete matching process."""
        resume = "I have 5 years experience with Python and Django"
        job = "We need Python and Django developer with 5 years experience"
        
        report = self.matcher.match_resume_to_job(resume, job, verbose=False)
        
        self.assertIn('match_percentage', report)
        self.assertIn('skill_match_percentage', report)
        self.assertGreater(report['match_percentage'], 0)


class TestIntegration(unittest.TestCase):
    """Integration tests."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.matcher = ResumeMatcher()
    
    def test_full_workflow(self):
        """Test complete workflow."""
        resume_text = """
        JOHN DOE
        Senior Python Developer
        5 years experience
        
        Skills: Python, Django, Flask, PostgreSQL, React, Docker
        """
        
        job_text = """
        Senior Python Developer Required
        
        Must have:
        - 5+ years Python
        - Django or Flask
        - PostgreSQL
        - React frontend
        - Docker deployment
        """
        
        report = self.matcher.match_resume_to_job(resume_text, job_text, verbose=False)
        
        # Should be a good match
        self.assertGreater(report['match_percentage'], 50)
        self.assertGreater(report['skill_match_percentage'], 50)


def run_tests():
    """Run all tests."""
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestTextProcessor))
    suite.addTests(loader.loadTestsFromTestCase(TestSkillExtractor))
    suite.addTests(loader.loadTestsFromTestCase(TestResumeMatcher))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
