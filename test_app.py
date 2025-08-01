#!/usr/bin/env python3
"""
Simple test script for TalentScout AI Hiring Assistant
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import generate_technical_questions, validate_email
from config import TECH_QUESTIONS, APP_CONFIG

def test_question_generation():
    """Test technical question generation"""
    print("Testing question generation...")
    
    # Test single technology
    questions = generate_technical_questions("python")
    assert len(questions) <= APP_CONFIG['max_questions'], "Too many questions generated"
    assert len(questions) > 0, "No questions generated for Python"
    print(f"[OK] Python questions: {len(questions)} generated")
    
    # Test multiple technologies
    questions = generate_technical_questions("python, react, sql")
    assert len(questions) <= APP_CONFIG['max_questions'], "Too many questions for multiple techs"
    print(f"[OK] Multiple tech questions: {len(questions)} generated")
    
    # Test unknown technology
    questions = generate_technical_questions("unknown_tech")
    assert len(questions) == 0, "Questions generated for unknown technology"
    print("[OK] Unknown technology handled correctly")

def test_email_validation():
    """Test email validation function"""
    print("\nTesting email validation...")
    
    valid_emails = ["test@example.com", "user.name@domain.co.uk", "123@test.org"]
    invalid_emails = ["invalid", "@domain.com", "user@", "user@domain"]
    
    for email in valid_emails:
        assert validate_email(email), f"Valid email {email} rejected"
    print("[OK] Valid emails accepted")
    
    for email in invalid_emails:
        assert not validate_email(email), f"Invalid email {email} accepted"
    print("[OK] Invalid emails rejected")

def test_config_loading():
    """Test configuration loading"""
    print("\nTesting configuration...")
    
    assert isinstance(TECH_QUESTIONS, dict), "TECH_QUESTIONS not loaded as dict"
    assert len(TECH_QUESTIONS) > 0, "No tech questions loaded"
    assert 'python' in TECH_QUESTIONS, "Python questions not found"
    print("[OK] Configuration loaded successfully")

def main():
    """Run all tests"""
    print("Running TalentScout tests...\n")
    
    try:
        test_config_loading()
        test_question_generation()
        test_email_validation()
        print("\n[SUCCESS] All tests passed!")
        return True
    except AssertionError as e:
        print(f"\n[FAILED] Test failed: {e}")
        return False
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)