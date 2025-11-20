"""
Configuration Module for Content Creation Agent

This module handles all configuration settings including:
- API keys and endpoints
- Default parameters
- Logging configuration
- Error handling settings

Author: AI Content Creator
Version: 1.0.0
"""

import os
import logging
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ============================================
# LOGGING CONFIGURATION
# ============================================

def configure_logging(
    level: int = logging.INFO,
    format_string: Optional[str] = None
) -> None:
    """
    Configure logging for the application.

    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        format_string: Custom format string for logs
    """
    if format_string is None:
        format_string = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    logging.basicConfig(
        level=level,
        format=format_string,
        handlers=[
            logging.FileHandler('content_agent.log'),
            logging.StreamHandler()
        ]
    )


# ============================================
# API CONFIGURATION
# ============================================

class APIConfig:
    """API configuration and settings"""

    # Gemini API Settings
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = "gemini-pro"
    GEMINI_TEMPERATURE = 0.7
    GEMINI_MAX_TOKENS = 500
    GEMINI_TOP_P = 0.9
    GEMINI_TOP_K = 40

    # Pollinations API Settings
    POLLINATIONS_API_URL = os.getenv(
        "POLLINATIONS_API_URL",
        "https://api.pollinations.ai/v1"
    )
    POLLINATIONS_TIMEOUT = 60
    POLLINATIONS_MAX_RETRIES = 3
    POLLINATIONS_RETRY_DELAY = 2  # seconds

    # Fallback Services
    PLACEHOLDER_SERVICE_URL = "https://via.placeholder.com"

    @classmethod
    def validate_keys(cls) -> bool:
        """
        Validate that all required API keys are configured.

        Returns:
            bool: True if all required keys are present

        Raises:
            ValueError: If required keys are missing
        """
        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not configured. "
                "Set it in your .env file or as an environment variable."
            )
        return True


# ============================================
# DEFAULT AGENT SETTINGS
# ============================================

class AgentDefaults:
    """Default settings for the Content Creation Agent"""

    # Script Generation Defaults
    DEFAULT_SCRIPT_TONE = "casual"
    DEFAULT_SCRIPT_MAX_WORDS = 100
    DEFAULT_SCRIPT_INCLUDE_CTA = True

    # Thumbnail Generation Defaults
    DEFAULT_THUMBNAIL_STYLE = "minimalistic"
    DEFAULT_THUMBNAIL_WIDTH = 1280
    DEFAULT_THUMBNAIL_HEIGHT = 720
    DEFAULT_THUMBNAIL_QUALITY = "high"

    # Posting Schedule Defaults
    DEFAULT_TIMEZONE = "UTC"
    DEFAULT_DAYS_AHEAD = 1
    WEEKDAY_OPTIMAL_HOURS = (19, 21)  # 7 PM - 9 PM
    WEEKEND_OPTIMAL_HOURS = (12, 15)  # 12 PM - 3 PM

    # Output Defaults
    DEFAULT_OUTPUT_FORMAT = "json"  # json, text, html
    DEFAULT_SAVE_TO_FILE = True
    DEFAULT_OUTPUT_FILENAME = "generated_content.json"


# ============================================
# ERROR HANDLING CONFIGURATION
# ============================================

class ErrorHandling:
    """Configuration for error handling and recovery"""

    # Retry settings
    MAX_API_RETRIES = 3
    RETRY_DELAY = 2  # seconds
    EXPONENTIAL_BACKOFF = True
    BACKOFF_FACTOR = 2

    # Fallback settings
    USE_FALLBACK_ON_ERROR = True
    FALLBACK_THUMBNAIL_URL = "https://via.placeholder.com/1280x720?text=Thumbnail"
    FALLBACK_SCRIPT = "Unable to generate script. Please try again later."

    # Timeout settings
    API_TIMEOUT = 60  # seconds
    SCRIPT_GENERATION_TIMEOUT = 45
    THUMBNAIL_GENERATION_TIMEOUT = 60


# ============================================
# FEATURE FLAGS
# ============================================

class FeatureFlags:
    """Feature flags for experimental or optional features"""

    # Enable/disable features
    ENABLE_SCRIPT_CACHING = True
    ENABLE_THUMBNAIL_CACHING = True
    ENABLE_ANALYTICS = False
    ENABLE_ADVANCED_SCHEDULING = False

    # Experimental features
    ENABLE_MULTI_LANGUAGE_SCRIPTS = False
    ENABLE_VOICE_OVER_GENERATION = False
    ENABLE_SUBTITLE_GENERATION = False


# ============================================
# SUPPORTED VALUES
# ============================================

class SupportedValues:
    """Supported values for various configurations"""

    SCRIPT_TONES = ["funny", "informative", "serious", "casual"]
    THUMBNAIL_STYLES = ["cartoonish", "realistic", "minimalistic"]
    OUTPUT_FORMATS = ["json", "text", "html"]
    
    # Common timezones
    COMMON_TIMEZONES = [
        "UTC",
        "America/New_York",
        "America/Los_Angeles",
        "America/Chicago",
        "Europe/London",
        "Europe/Paris",
        "Europe/Berlin",
        "Asia/Tokyo",
        "Asia/Shanghai",
        "Asia/Hong_Kong",
        "Asia/Singapore",
        "Asia/Dubai",
        "Asia/Kolkata",
        "Australia/Sydney",
        "Australia/Melbourne",
        "Brazil/East",
        "Canada/Pacific",
        "Canada/Mountain",
        "Canada/Central",
        "Canada/Eastern",
    ]


# ============================================
# VALIDATION HELPER
# ============================================

def get_config_status() -> dict:
    """
    Get current configuration status.

    Returns:
        dict: Configuration status including API keys, features, etc.
    """
    status = {
        "api_keys": {
            "gemini_configured": bool(APIConfig.GEMINI_API_KEY),
            "pollinations_url_set": bool(APIConfig.POLLINATIONS_API_URL),
        },
        "defaults": {
            "script_tone": AgentDefaults.DEFAULT_SCRIPT_TONE,
            "thumbnail_style": AgentDefaults.DEFAULT_THUMBNAIL_STYLE,
            "timezone": AgentDefaults.DEFAULT_TIMEZONE,
        },
        "features": {
            "caching_enabled": FeatureFlags.ENABLE_SCRIPT_CACHING,
            "analytics_enabled": FeatureFlags.ENABLE_ANALYTICS,
        },
        "error_handling": {
            "max_retries": ErrorHandling.MAX_API_RETRIES,
            "fallback_enabled": ErrorHandling.USE_FALLBACK_ON_ERROR,
        }
    }
    return status


def print_config_summary() -> None:
    """Print a summary of current configuration"""
    status = get_config_status()
    
    print("\n" + "="*60)
    print("CONFIGURATION SUMMARY")
    print("="*60)
    
    print("\nAPI Keys:")
    print(f"  ✓ Gemini API: {'Configured' if status['api_keys']['gemini_configured'] else '⚠ Not configured'}")
    print(f"  ✓ Pollinations URL: {'Set' if status['api_keys']['pollinations_url_set'] else '⚠ Not set'}")
    
    print("\nDefaults:")
    print(f"  • Script Tone: {status['defaults']['script_tone']}")
    print(f"  • Thumbnail Style: {status['defaults']['thumbnail_style']}")
    print(f"  • Timezone: {status['defaults']['timezone']}")
    
    print("\nFeatures:")
    print(f"  • Caching: {'Enabled' if status['features']['caching_enabled'] else 'Disabled'}")
    print(f"  • Analytics: {'Enabled' if status['features']['analytics_enabled'] else 'Disabled'}")
    
    print("\nError Handling:")
    print(f"  • Max Retries: {status['error_handling']['max_retries']}")
    print(f"  • Fallback: {'Enabled' if status['error_handling']['fallback_enabled'] else 'Disabled'}")
    
    print("="*60 + "\n")


if __name__ == "__main__":
    # Print configuration summary when run as main
    print_config_summary()
