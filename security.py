"""
Security and Validation Module for Content Creation Agent

This module provides security utilities and input validation functions.

Author: AI Content Creator
Version: 1.0.0
"""

import re
import os
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)


def validate_api_key(api_key: str, key_type: str = "generic") -> bool:
    """
    Validate API key format and basic security checks.
    
    Args:
        api_key: The API key to validate
        key_type: Type of API key (gemini, openai, etc.)
    
    Returns:
        bool: True if key appears valid
    """
    if not api_key or not isinstance(api_key, str):
        return False
    
    api_key = api_key.strip()
    
    # Basic length and format checks
    if len(api_key) < 10:
        return False
    
    # Check for common test/placeholder values
    invalid_patterns = [
        "your_api_key_here",
        "test_key",
        "placeholder",
        "example_key",
        "fake_key"
    ]
    
    if any(pattern in api_key.lower() for pattern in invalid_patterns):
        return False
    
    # Specific validation for different key types
    if key_type.lower() == "gemini":
        # Gemini keys typically start with "AIza"
        if not api_key.startswith("AIza"):
            logger.warning("Gemini API key should start with 'AIza'")
            return False
        if len(api_key) < 35:
            logger.warning("Gemini API key appears too short")
            return False
    
    return True


def sanitize_input(text: str, max_length: int = 1000) -> str:
    """
    Sanitize user input to prevent injection attacks.
    
    Args:
        text: Input text to sanitize
        max_length: Maximum allowed length
    
    Returns:
        str: Sanitized text
    """
    if not text or not isinstance(text, str):
        return ""
    
    # Remove null bytes and control characters
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)
    
    # Limit length
    text = text[:max_length]
    
    # Remove potentially dangerous patterns
    dangerous_patterns = [
        r'<script[^>]*>.*?</script>',
        r'javascript:',
        r'vbscript:',
        r'on\w+\s*=',
        r'eval\s*\(',
        r'exec\s*\(',
    ]
    
    for pattern in dangerous_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE | re.DOTALL)
    
    return text.strip()


def validate_file_path(file_path: str, allowed_extensions: Optional[list] = None) -> bool:
    """
    Validate file path for security.
    
    Args:
        file_path: Path to validate
        allowed_extensions: List of allowed file extensions
    
    Returns:
        bool: True if path is safe
    """
    if not file_path or not isinstance(file_path, str):
        return False
    
    # Check for path traversal attempts
    if '..' in file_path or file_path.startswith('/'):
        return False
    
    # Check for dangerous characters
    dangerous_chars = ['<', '>', ':', '"', '|', '?', '*']
    if any(char in file_path for char in dangerous_chars):
        return False
    
    # Check file extension if specified
    if allowed_extensions:
        _, ext = os.path.splitext(file_path.lower())
        if ext not in allowed_extensions:
            return False
    
    return True


def mask_sensitive_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Mask sensitive data in dictionaries for logging.
    
    Args:
        data: Dictionary that may contain sensitive data
    
    Returns:
        Dict with sensitive values masked
    """
    if not isinstance(data, dict):
        return data
    
    sensitive_keys = [
        'api_key', 'password', 'token', 'secret', 'key',
        'gemini_api_key', 'openai_api_key'
    ]
    
    masked_data = {}
    for key, value in data.items():
        if any(sensitive in key.lower() for sensitive in sensitive_keys):
            if isinstance(value, str) and len(value) > 8:
                masked_data[key] = value[:4] + '*' * (len(value) - 8) + value[-4:]
            else:
                masked_data[key] = '***masked***'
        else:
            masked_data[key] = value
    
    return masked_data


def check_rate_limit(api_calls: int, time_window: int = 60, max_calls: int = 60) -> bool:
    """
    Simple rate limiting check.
    
    Args:
        api_calls: Number of API calls made
        time_window: Time window in seconds
        max_calls: Maximum calls allowed in time window
    
    Returns:
        bool: True if within rate limit
    """
    return api_calls <= max_calls


def validate_url(url: str) -> bool:
    """
    Validate URL format and security.
    
    Args:
        url: URL to validate
    
    Returns:
        bool: True if URL appears safe
    """
    if not url or not isinstance(url, str):
        return False
    
    # Basic URL pattern
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    if not url_pattern.match(url):
        return False
    
    # Check for dangerous protocols
    dangerous_protocols = ['javascript:', 'vbscript:', 'data:', 'file:']
    if any(url.lower().startswith(proto) for proto in dangerous_protocols):
        return False
    
    return True


class SecurityConfig:
    """Security configuration settings"""
    
    # Input validation limits
    MAX_TOPIC_LENGTH = 500
    MAX_FILENAME_LENGTH = 255
    MAX_SCRIPT_LENGTH = 10000
    
    # API security
    REQUIRE_HTTPS = True
    VALIDATE_SSL = True
    
    # Rate limiting
    DEFAULT_RATE_LIMIT = 60  # requests per minute
    
    # Allowed file extensions
    ALLOWED_OUTPUT_EXTENSIONS = ['.json', '.txt', '.md']
    
    @classmethod
    def get_security_headers(cls) -> Dict[str, str]:
        """Get recommended security headers for HTTP requests"""
        return {
            'User-Agent': 'ContentCreationAgent/1.0.0',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        }