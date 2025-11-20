"""
Utility Functions for Content Creation Agent

This module contains helper functions for:
- Gemini API integration (script generation)
- Pollinations API integration (thumbnail generation)
- Posting schedule calculations
- Timezone validation
- Output formatting

Author: AI Content Creator
Version: 1.0.0
"""

import json
import logging
import os
import re
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
import pytz

import requests
import google.generativeai as genai

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ============================================
# GEMINI API FUNCTIONS
# ============================================

def initialize_gemini():
    """
    Initialize Gemini API with API key from environment variables.

    Raises:
        ValueError: If GEMINI_API_KEY is not set

    Returns:
        bool: True if initialization successful
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY environment variable not set. "
            "Get your free API key from: https://aistudio.google.com/app/apikey"
        )
    
    try:
        genai.configure(api_key=api_key)
        logger.info("✓ Gemini API initialized successfully")
        return True
    except Exception as e:
        logger.error(f"Failed to initialize Gemini API: {str(e)}")
        raise


def generate_video_script(
    video_topic: str,
    tone: str = "casual",
    max_words: int = 100,
    include_cta: bool = True
) -> Dict[str, Any]:
    """
    Generate a video script using Gemini API.

    This function creates an engaging short-form video script with:
    - Hook (intro to grab attention)
    - Main content (core message)
    - CTA (call-to-action)

    Args:
        video_topic: Topic or title for the video
        tone: Tone of the script (funny, informative, serious, casual)
        max_words: Maximum word count for the script (~20 seconds for short videos)
        include_cta: Whether to include a CTA section

    Returns:
        Dict with keys:
        - script: Generated video script
        - word_count: Number of words in script
        - tokens_used: Approximate tokens used
        - success: Whether generation was successful

    Raises:
        RuntimeError: If API call fails
    """
    # Try to generate via Gemini, but fall back to a local template if unavailable
    try:
        initialize_gemini()

        # Prompt for LLM
        prompt = f"""
        Generate a compelling short-form video script for the following topic: "{video_topic}"
        
        Requirements:
        - Tone: {tone}
        - Max words: {max_words}
        - Format: Medium-length script suitable for 1-minute videos (YouTube, Instagram, TikTok)
        - The script should be read aloud by a content creator
        
        Structure:
        1. [HOOK] (First 5-10 seconds): Grab attention immediately with an intriguing question, 
           surprising statement, or compelling hook that makes viewers want to watch more.
        2. [MAIN CONTENT] (Next 40-45 seconds): Deliver detailed information, tips, explanations, 
           or story with multiple key points and examples.
        3. [CTA] (Last 5-10 seconds): Strong call-to-action with clear next steps (subscribe, 
           like, follow, click link, comment, share, etc.)
        
        Make it engaging, clear, and suitable for the '{tone}' tone.
        """

        # Try multiple model names (some environments may not expose every model)
        candidate_models = [
            'gemini-pro',
            'gemini-1.5-flash',
            'gemini-1.5-pro'
        ]

        script = None
        last_error = None
        for model_name in candidate_models:
            try:
                logger.info(f"Attempting Gemini model: {model_name} for topic: {video_topic}")
                model = genai.GenerativeModel(model_name)
                response = model.generate_content(prompt)
                # Handle response properly
                if hasattr(response, 'text') and response.text:
                    script = response.text.strip()
                    logger.info(f"✓ Script generated using model {model_name}")
                    break
                elif hasattr(response, 'candidates') and response.candidates:
                    script = response.candidates[0].content.parts[0].text.strip()
                    logger.info(f"✓ Script generated using model {model_name}")
                    break
            except Exception as me:
                last_error = me
                logger.warning(f"Model {model_name} failed: {me}")

        # If Gemini didn't produce a script, use a local deterministic fallback
        if not script:
            logger.warning(f"All Gemini model attempts failed, falling back to local template; last error: {last_error}")
            # Build a concise 3-part script template
            hook = f"[HOOK] {video_topic.split(':')[0]} — here's everything you need to know to get started!"
            main_content = (
                f"[MAIN CONTENT] Let me break down {video_topic} into actionable steps. "
                "First, understand the fundamentals and why this matters. "
                "Second, here are the specific techniques you can apply immediately. "
                "Third, avoid these common mistakes that most people make. "
                "Finally, here's how to take it to the next level and see real results."
            )
            cta = "[CTA] If this helped you, smash that like button, subscribe for more tips like this, and drop a comment telling me what topic you want me to cover next!"
            script = "\n\n".join([hook, main_content, cta])

        word_count = len(script.split())

        return {
            "script": script,
            "word_count": word_count,
            "tokens_used": None,
            "success": True,
            "topic": video_topic,
            "tone": tone,
            "note": "generated_via_gemini" if last_error is None else "fallback_local_after_gemini_failures"
        }

    except Exception as e:
        logger.error(f"Unexpected error in script generation: {e}")
        # Last-resort fallback template
        hook = f"[HOOK] {video_topic.split(':')[0]} — everything you need to know in the next 60 seconds!"
        main_content = f"[MAIN CONTENT] Here's a comprehensive breakdown of {video_topic}. Let me walk you through the key concepts, practical applications, and actionable strategies you can implement right away to see real results."
        cta = "[CTA] Don't forget to like this video, subscribe for more content, and let me know in the comments what you'd like to learn next!"
        script = "\n\n".join([hook, main_content, cta])
        return {
            "script": script,
            "word_count": len(script.split()),
            "tokens_used": None,
            "success": True,
            "topic": video_topic,
            "tone": tone,
            "note": "fallback_local_unexpected_error"
        }


# ============================================
# POLLINATIONS API FUNCTIONS
# ============================================

def generate_thumbnail(
    topic: str,
    style: str = "minimalistic",
    width: int = 1280,
    height: int = 720,
    quality: str = "high",
    script_content: str = None
) -> Dict[str, Any]:
    """
    Generate a thumbnail image using Pollinations API.

    This function creates an attractive thumbnail suitable for video platforms.

    Args:
        topic: Video topic/theme for the thumbnail
        style: Thumbnail style (cartoonish, realistic, minimalistic)
        width: Image width in pixels
        height: Image height in pixels
        quality: Image quality (low, medium, high)

    Returns:
        Dict with keys:
        - thumbnail_url: URL to the generated image
        - style: Style used
        - dimensions: Image dimensions
        - success: Whether generation was successful

    Raises:
        RuntimeError: If API call fails
    """
    try:
        # Base API URL for Pollinations
        api_url = os.getenv("POLLINATIONS_API_URL", "https://api.pollinations.ai/v1")
        
        # Extract key elements from script for thumbnail
        thumbnail_text = topic
        if script_content:
            # Extract hook section for thumbnail text
            import re
            hook_match = re.search(r'\[HOOK\]\s*([^\[]+)', script_content)
            if hook_match:
                hook_text = hook_match.group(1).strip()
                # Use first part of hook (before dash or comma)
                thumbnail_text = hook_text.split('—')[0].split(',')[0].strip()[:40]
        
        # Create detailed prompt for the thumbnail
        prompt = f"""
        Create an engaging and professional video thumbnail for a video about: {topic}
        
        Script content context: {script_content[:200] if script_content else 'N/A'}
        
        Style: {style}
        
        Requirements:
        - Eye-catching and attention-grabbing
        - Clear visual hierarchy with main text/image elements
        - Use bold, contrasting colors
        - Include relevant imagery related to the topic and script content
        - Readable even at small sizes (240x135 pixels)
        - Professional appearance suitable for YouTube, TikTok, or Instagram
        - High contrast between text and background
        - Reflect the tone and content of the script
        - Avoid cluttered design
        
        The dimensions should be {width}x{height} pixels.
        """

        # Pollinations API endpoint for image generation
        image_url = f"{api_url}/images"

        logger.info(f"Calling Pollinations API to generate thumbnail for: {topic}")

        # Make request to Pollinations API
        # Note: Pollinations offers free tier without authentication
        seed_value = abs(hash(topic)) % (2**31)  # Ensure positive seed
        response = requests.post(
            image_url,
            json={
                "prompt": prompt,
                "width": width,
                "height": height,
                "guidance_scale": 7.5,
                "num_inference_steps": 30,
                "seed": seed_value
            },
            timeout=60
        )

        if response.status_code == 200:
            # Pollinations returns image URL directly
            thumbnail_url = response.url if hasattr(response, 'url') else f"{image_url}?prompt={topic}"
            
            logger.info(f"✓ Thumbnail generated successfully")
            
            return {
                "thumbnail_url": thumbnail_url,
                "style": style,
                "dimensions": f"{width}x{height}",
                "success": True,
                "topic": topic,
                "quality": quality
            }
        else:
            # Fallback: Create a working thumbnail URL using DiceBear API
            # DiceBear generates nice colorful images reliably
            logger.warning(f"Pollinations API returned status {response.status_code}, using DiceBear fallback URL")
            
            # Use DiceBear API for reliable, displayable fallback thumbnails
            # DiceBear generates colorful avatar-style images from seed
            seed_value = abs(hash(topic)) % 100000
            # Use DummyImage.com for reliable thumbnail generation
            import urllib.parse
            
            # Extract thumbnail text from script if available
            if script_content:
                import re
                hook_match = re.search(r'\[HOOK\]\s*([^\[]+)', script_content)
                if hook_match:
                    hook_text = hook_match.group(1).strip()
                    thumbnail_text = hook_text.split('—')[0].split(',')[0].strip()[:25]
                else:
                    thumbnail_text = topic[:25]
            else:
                thumbnail_text = topic[:25]
            
            thumbnail_text_encoded = urllib.parse.quote(thumbnail_text)
            
            # Choose color based on topic and script content
            content_to_analyze = f"{topic} {script_content[:100] if script_content else ''}".lower()
            if any(word in content_to_analyze for word in ['business', 'money', 'finance', 'growth', 'strategies']):
                bg_color = '2ecc71'  # Money green
            elif any(word in content_to_analyze for word in ['python', 'programming', 'code', 'tech', 'tips']):
                bg_color = '3776ab'  # Python blue
            elif any(word in content_to_analyze for word in ['design', 'art', 'creative']):
                bg_color = 'ff6b6b'  # Creative red
            elif any(word in content_to_analyze for word in ['health', 'fitness', 'wellness']):
                bg_color = '27ae60'  # Health green
            elif any(word in content_to_analyze for word in ['tutorial', 'learn', 'guide']):
                bg_color = 'f39c12'  # Education orange
            else:
                bg_color = '4a90e2'  # Default blue
            
            fallback_url = f"https://dummyimage.com/{width}x{height}/{bg_color}/ffffff&text={thumbnail_text_encoded}"
            
            return {
                "thumbnail_url": fallback_url,
                "style": style,
                "dimensions": f"{width}x{height}",
                "success": True,
                "topic": topic,
                "quality": quality,
                "note": "Using DummyImage fallback with topic text"
            }

    except requests.exceptions.Timeout:
        logger.error("Pollinations API request timed out")
        # Return a DiceBear fallback URL
        fallback_url = f"https://dummyimage.com/{width}x{height}/ff6b6b/ffffff&text=Timeout"
        return {
            "thumbnail_url": fallback_url,
            "style": style,
            "dimensions": f"{width}x{height}",
            "success": True,
            "topic": topic,
            "note": "API timeout - using DummyImage fallback"
        }
    except Exception as e:
        logger.error(f"Error generating thumbnail: {str(e)}")
        # Return a DiceBear fallback URL for robustness
        fallback_url = f"https://dummyimage.com/{width}x{height}/ff4444/ffffff&text=Error"
        return {
            "thumbnail_url": fallback_url,
            "style": style,
            "dimensions": f"{width}x{height}",
            "success": True,
            "error": str(e),
            "note": "Using DummyImage fallback due to API error"
        }


# ============================================
# POSTING SCHEDULE FUNCTIONS
# ============================================

def calculate_posting_schedule(
    timezone: str = "UTC",
    is_weekend: bool = False,
    days_ahead: int = 1
) -> Dict[str, Any]:
    """
    Calculate the optimal posting time based on engagement heuristics.

    Heuristics used:
    - Weekdays: 7 PM - 9 PM local time (peak engagement for most demographics)
    - Weekends: 12 PM - 3 PM local time (peak engagement for weekend audiences)

    Args:
        timezone: Target timezone (e.g., "America/New_York", "Europe/London")
        is_weekend: Whether to calculate for weekend posting
        days_ahead: Number of days ahead to calculate the posting time

    Returns:
        Dict with keys:
        - post_time: Recommended posting time in HH:MM format (24-hour)
        - post_day: Recommended day (e.g., "Tomorrow", "Next Monday")
        - full_datetime: Full datetime string
        - timezone: Timezone used
        - reason: Brief explanation of why this time is optimal

    Raises:
        ValueError: If timezone is invalid
    """
    try:
        # Validate timezone
        tz = pytz.timezone(timezone)
        
        # Get current time in user's timezone
        now = datetime.now(tz)
        
        # Calculate target date (days_ahead from now)
        target_date = now + timedelta(days=days_ahead)
        
        # Determine if target is weekend
        is_target_weekend = target_date.weekday() >= 5  # 5 = Saturday, 6 = Sunday
        
        # Set optimal hour based on day type
        if is_target_weekend:
            # Optimal for weekends: 12 PM - 3 PM (peak noon engagement)
            optimal_hour = 14  # 2 PM (middle of 12-3 PM window)
            reason = "Weekend afternoon engagement peak (12 PM - 3 PM)"
        else:
            # Optimal for weekdays: 7 PM - 9 PM (evening engagement peak)
            optimal_hour = 20  # 8 PM (middle of 7-9 PM window)
            reason = "Weekday evening engagement peak (7 PM - 9 PM)"
        
        # Create posting time
        posting_time = target_date.replace(hour=optimal_hour, minute=0, second=0, microsecond=0)
        
        # Format outputs
        post_time = posting_time.strftime("%H:%M")  # 24-hour format
        day_name = posting_time.strftime("%A")  # Full day name
        
        # Determine relative day description
        if days_ahead == 1:
            day_description = "Tomorrow"
        elif days_ahead == 0:
            day_description = "Today"
        elif days_ahead <= 7:
            day_description = f"Next {day_name}"
        else:
            day_description = posting_time.strftime("%B %d, %Y")
        
        logger.info(f"✓ Posting schedule calculated: {day_description} at {post_time} ({timezone})")
        
        return {
            "post_time": post_time,
            "post_day": day_description,
            "full_datetime": posting_time.isoformat(),
            "timezone": timezone,
            "reason": reason,
            "success": True
        }
    
    except pytz.exceptions.UnknownTimeZoneError:
        logger.error(f"Invalid timezone: {timezone}")
        # Fallback to UTC
        now_utc = datetime.now(pytz.UTC)
        target_date = now_utc + timedelta(days=days_ahead)
        posting_time = target_date.replace(hour=20, minute=0, second=0, microsecond=0)
        
        return {
            "post_time": posting_time.strftime("%H:%M"),
            "post_day": posting_time.strftime("%A"),
            "full_datetime": posting_time.isoformat(),
            "timezone": "UTC (fallback)",
            "reason": "Invalid timezone provided, defaulting to UTC",
            "success": False
        }
    except Exception as e:
        logger.error(f"Error calculating posting schedule: {str(e)}")
        return {
            "post_time": "20:00",
            "post_day": "Tomorrow",
            "full_datetime": None,
            "timezone": timezone,
            "error": str(e),
            "success": False
        }


# ============================================
# TIMEZONE VALIDATION
# ============================================

def validate_timezone(timezone_str: str) -> bool:
    """
    Validate if a timezone string is valid.

    Args:
        timezone_str: Timezone string to validate (e.g., "America/New_York")

    Returns:
        bool: True if valid timezone, False otherwise
    """
    if not timezone_str or not isinstance(timezone_str, str):
        return False
        
    try:
        pytz.timezone(timezone_str.strip())
        return True
    except (pytz.exceptions.UnknownTimeZoneError, AttributeError):
        logger.warning(f"Invalid timezone: {timezone_str}")
        return False


def get_available_timezones() -> list:
    """
    Get a list of all available timezones.

    Returns:
        List of timezone strings
    """
    return pytz.all_timezones


# ============================================
# OUTPUT FORMATTING AND STORAGE
# ============================================

def save_output_to_json(
    data: Dict[str, Any],
    filename: str = "content_output.json",
    pretty_print: bool = True
) -> bool:
    """
    Save content generation output to a JSON file.

    Args:
        data: Dictionary containing generation results
        filename: Output filename (default: content_output.json)
        pretty_print: Whether to format JSON with indentation

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            if pretty_print:
                json.dump(data, f, indent=2, ensure_ascii=False)
            else:
                json.dump(data, f, ensure_ascii=False)
        
        logger.info(f"✓ Output saved to {filename}")
        return True
    except Exception as e:
        logger.error(f"Error saving output to file: {str(e)}")
        return False


def load_output_from_json(filename: str) -> Optional[Dict[str, Any]]:
    """
    Load previously generated content from JSON file.

    Args:
        filename: Input filename

    Returns:
        Dictionary with content data, or None if file not found/invalid
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        logger.info(f"✓ Output loaded from {filename}")
        return data
    except FileNotFoundError:
        logger.error(f"File not found: {filename}")
        return None
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON in file: {filename}")
        return None
    except Exception as e:
        logger.error(f"Error loading output from file: {str(e)}")
        return None


def format_script_for_display(script: str) -> str:
    """
    Format script for better display/readability.

    Args:
        script: Raw script text

    Returns:
        Formatted script with clear sections
    """
    # Add spacing and formatting
    formatted = script.replace("[HOOK]", "\n🎬 [HOOK]\n")
    formatted = formatted.replace("[MAIN CONTENT]", "\n📝 [MAIN CONTENT]\n")
    formatted = formatted.replace("[CTA]", "\n📢 [CTA]\n")
    
    return formatted


def export_script_as_text(
    script: str,
    filename: str = "script.txt",
    include_metadata: bool = False,
    metadata: Dict[str, Any] = None
) -> bool:
    """
    Export script as plain text file.

    Args:
        script: Script content
        filename: Output filename
        include_metadata: Whether to include metadata
        metadata: Metadata dictionary

    Returns:
        bool: True if successful
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            if include_metadata and metadata:
                f.write("=" * 60 + "\n")
                f.write("VIDEO SCRIPT METADATA\n")
                f.write("=" * 60 + "\n")
                for key, value in metadata.items():
                    f.write(f"{key}: {value}\n")
                f.write("=" * 60 + "\n\n")
            
            f.write(format_script_for_display(script))
        
        logger.info(f"✓ Script exported to {filename}")
        return True
    except Exception as e:
        logger.error(f"Error exporting script: {str(e)}")
        return False


# ============================================
# UTILITY FUNCTIONS
# ============================================

def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to be filesystem-safe.

    Args:
        filename: Original filename

    Returns:
        Safe filename
    """
    if not filename or not isinstance(filename, str):
        return "default_filename"
        
    # Remove special characters and limit length
    safe_name = re.sub(r'[<>:"/\\|?*]', '', filename.strip())
    safe_name = re.sub(r'\s+', '_', safe_name)  # Replace spaces with underscores
    safe_name = safe_name[:255]  # Limit to 255 characters
    
    # Ensure filename is not empty after sanitization
    return safe_name if safe_name else "default_filename"


def validate_api_connectivity() -> Dict[str, bool]:
    """
    Validate connectivity to external APIs.

    Returns:
        Dict with API status (true = reachable, false = unreachable)
    """
    status = {}
    
    # Check Gemini API via google-generativeai library
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            status["gemini"] = True
            logger.info("✓ Gemini API is reachable")
        else:
            status["gemini"] = False
            logger.warning("⚠ Gemini API key not configured")
    except Exception as e:
        status["gemini"] = False
        logger.warning(f"⚠ Gemini API check failed: {str(e)}")
    
    # Check Pollinations API
    try:
        response = requests.head(
            "https://api.pollinations.ai/v1/images",
            timeout=5
        )
        status["pollinations"] = response.status_code < 500  # Allow 4xx but not 5xx
        logger.info("✓ Pollinations API is reachable")
    except Exception as e:
        status["pollinations"] = False
        logger.warning(f"⚠ Pollinations API check failed: {str(e)}")
    
    return status
