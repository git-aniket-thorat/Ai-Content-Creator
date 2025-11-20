"""
Test script to validate all security and code quality fixes

This script tests the fixes applied to resolve code quality issues.

Author: AI Content Creator
Version: 1.0.0
"""

import os
import sys
import tempfile
import json
from pathlib import Path

def test_security_module():
    """Test security module functions"""
    print("Testing security module...")
    
    try:
        from security import (
            validate_api_key, 
            sanitize_input, 
            validate_file_path,
            validate_url,
            SecurityConfig
        )
        
        # Test API key validation
        assert validate_api_key("AIzaSyA5o-CesgCo_q0S7cfCXnSaSfkPscfAjgY", "gemini") == True
        assert validate_api_key("invalid_key", "gemini") == False
        assert validate_api_key("your_api_key_here", "gemini") == False
        
        # Test input sanitization
        clean_input = sanitize_input("Hello World!")
        assert clean_input == "Hello World!"
        
        malicious_input = sanitize_input("<script>alert('xss')</script>")
        assert "<script>" not in malicious_input
        
        # Test file path validation
        assert validate_file_path("output.json") == True
        assert validate_file_path("../../../etc/passwd") == False
        assert validate_file_path("file<>.txt") == False
        
        # Test URL validation
        assert validate_url("https://api.example.com/v1") == True
        assert validate_url("javascript:alert('xss')") == False
        assert validate_url("not_a_url") == False
        
        print("[PASS] Security module tests passed")
        return True
        
    except Exception as e:
        print(f"[FAIL] Security module test failed: {e}")
        return False


def test_utils_functions():
    """Test utility functions"""
    print("Testing utility functions...")
    
    try:
        from utils import (
            validate_timezone,
            sanitize_filename,
            save_output_to_json,
            load_output_from_json
        )
        
        # Test timezone validation
        assert validate_timezone("UTC") == True
        assert validate_timezone("America/New_York") == True
        assert validate_timezone("Invalid/Timezone") == False
        assert validate_timezone("") == False
        assert validate_timezone(None) == False
        
        # Test filename sanitization
        safe_name = sanitize_filename("My File<>Name.txt")
        assert "<" not in safe_name and ">" not in safe_name
        
        empty_name = sanitize_filename("")
        assert empty_name == "default_filename"
        
        # Test JSON operations
        test_data = {"test": "data", "number": 123}
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_file = f.name
        
        # Test save
        assert save_output_to_json(test_data, temp_file) == True
        
        # Test load
        loaded_data = load_output_from_json(temp_file)
        assert loaded_data == test_data
        
        # Cleanup
        os.unlink(temp_file)
        
        print("[PASS] Utility functions tests passed")
        return True
        
    except Exception as e:
        print(f"[FAIL] Utility functions test failed: {e}")
        return False


def test_config_module():
    """Test configuration module"""
    print("Testing configuration module...")
    
    try:
        from config import (
            APIConfig,
            AgentDefaults,
            ErrorHandling,
            FeatureFlags,
            SupportedValues,
            get_config_status
        )
        
        # Test configuration classes exist and have expected attributes
        assert hasattr(APIConfig, 'GEMINI_MODEL')
        assert hasattr(AgentDefaults, 'DEFAULT_SCRIPT_TONE')
        assert hasattr(ErrorHandling, 'MAX_API_RETRIES')
        assert hasattr(FeatureFlags, 'ENABLE_SCRIPT_CACHING')
        assert hasattr(SupportedValues, 'SCRIPT_TONES')
        
        # Test config status
        status = get_config_status()
        assert isinstance(status, dict)
        assert 'api_keys' in status
        assert 'defaults' in status
        
        print("[PASS] Configuration module tests passed")
        return True
        
    except Exception as e:
        print(f"[FAIL] Configuration module test failed: {e}")
        return False


def test_agent_initialization():
    """Test agent initialization with security fixes"""
    print("Testing agent initialization...")
    
    try:
        # Set a test API key
        os.environ['GEMINI_API_KEY'] = 'AIzaSyA5o-CesgCo_q0S7cfCXnSaSfkPscfAjgY'
        
        from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle
        
        # Test normal initialization
        agent = ContentCreationAgent(
            script_tone=ScriptTone.CASUAL,
            thumbnail_style=ThumbnailStyle.MINIMALISTIC,
            timezone="UTC"
        )
        
        assert agent.script_tone == ScriptTone.CASUAL
        assert agent.thumbnail_style == ThumbnailStyle.MINIMALISTIC
        assert agent.timezone == "UTC"
        
        # Test with invalid timezone (should raise ValueError)
        try:
            ContentCreationAgent(timezone="Invalid/Timezone")
            assert False, "Should have raised ValueError for invalid timezone"
        except ValueError:
            pass  # Expected
        
        print("[PASS] Agent initialization tests passed")
        return True
        
    except Exception as e:
        print(f"[FAIL] Agent initialization test failed: {e}")
        return False


def test_input_validation():
    """Test input validation in content generation"""
    print("Testing input validation...")
    
    try:
        os.environ['GEMINI_API_KEY'] = 'AIzaSyA5o-CesgCo_q0S7cfCXnSaSfkPscfAjgY'
        
        from agent import ContentCreationAgent
        
        agent = ContentCreationAgent()
        
        # Test empty topic validation
        try:
            agent.generate_content(video_topic="")
            assert False, "Should have raised ValueError for empty topic"
        except ValueError:
            pass  # Expected
        
        # Test None topic validation
        try:
            agent.generate_content(video_topic=None)
            assert False, "Should have raised ValueError for None topic"
        except ValueError:
            pass  # Expected
        
        # Test whitespace-only topic validation
        try:
            agent.generate_content(video_topic="   ")
            assert False, "Should have raised ValueError for whitespace topic"
        except ValueError:
            pass  # Expected
        
        print("[PASS] Input validation tests passed")
        return True
        
    except Exception as e:
        print(f"[FAIL] Input validation test failed: {e}")
        return False


def test_file_security():
    """Test file operations security"""
    print("Testing file security...")
    
    try:
        from security import validate_file_path, SecurityConfig
        
        # Test allowed extensions
        allowed_exts = SecurityConfig.ALLOWED_OUTPUT_EXTENSIONS
        
        for ext in allowed_exts:
            test_file = f"test{ext}"
            assert validate_file_path(test_file, allowed_exts) == True
        
        # Test disallowed extension
        assert validate_file_path("test.exe", allowed_exts) == False
        
        # Test path traversal prevention
        assert validate_file_path("../../../etc/passwd") == False
        assert validate_file_path("..\\..\\windows\\system32") == False
        
        print("[PASS] File security tests passed")
        return True
        
    except Exception as e:
        print(f"[FAIL] File security test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("RUNNING SECURITY AND CODE QUALITY TESTS")
    print("=" * 60)
    
    tests = [
        test_security_module,
        test_utils_functions,
        test_config_module,
        test_agent_initialization,
        test_input_validation,
        test_file_security,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"[CRASH] Test {test.__name__} crashed: {e}")
            failed += 1
        print()
    
    print("=" * 60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed == 0:
        print("SUCCESS: All tests passed! Security fixes are working correctly.")
        return True
    else:
        print("WARNING: Some tests failed. Please review the issues above.")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)