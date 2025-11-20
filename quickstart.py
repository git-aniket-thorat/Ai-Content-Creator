"""
Quick Start Guide for Content Creation Agent

Run this script to quickly set up and test the agent.

Author: AI Content Creator
Version: 1.0.0
"""

import os
import sys
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def check_environment():
    """Check if environment is properly set up"""
    print_header("ENVIRONMENT CHECK")

    # Check Python version
    print(f"Python Version: {sys.version.split()[0]}")
    if sys.version_info < (3, 8):
        print("[ERROR] Python 3.8+ required!")
        return False
    print("[OK] Python version OK")

    # Check .env file
    if os.path.exists(".env"):
        print("[OK] .env file exists")

        # Check for API keys
        try:
            from dotenv import load_dotenv
            load_dotenv()
        except ImportError:
            print("[WARNING] python-dotenv not installed, using environment variables only")

        gemini_key = os.getenv("GEMINI_API_KEY")
        if gemini_key:
            print(f"[OK] GEMINI_API_KEY configured (starts with: {gemini_key[:10]}...)")
        else:
            print("[WARNING] GEMINI_API_KEY not found in .env")
            print("  Get one from: https://aistudio.google.com/app/apikey")
            return False
    else:
        print("[WARNING] .env file not found")
        print("  Run: cp .env.example .env")
        return False

    # Check required packages
    print("\nChecking dependencies...")
    required_packages = [
        "crewai",
        "google.generativeai",
        "requests",
        "pytz",
        "python-dotenv"
    ]

    package_import_map = {
        "crewai": "crewai",
        "google.generativeai": "google.generativeai",
        "requests": "requests",
        "pytz": "pytz",
        "python-dotenv": "dotenv"
    }
    
    missing_packages = []
    for package in required_packages:
        import_name = package_import_map.get(package, package)
        try:
            __import__(import_name)
            print(f"[OK] {package}")
        except ImportError:
            print(f"[MISSING] {package}")
            missing_packages.append(package)

    if missing_packages:
        print(f"\nInstall missing packages with:")
        print(f"  pip install {' '.join(missing_packages)}")
        return False

    return True


def validate_api_keys():
    """Validate that API keys are working"""
    print_header("API KEY VALIDATION")

    try:
        from config import APIConfig
        APIConfig.validate_keys()
        print("[OK] GEMINI_API_KEY is configured")
        return True
    except ValueError as e:
        print(f"[ERROR] {e}")
        return False


def run_basic_test():
    """Run a basic test to ensure everything works"""
    print_header("RUNNING BASIC TEST")

    try:
        from agent import ContentCreationAgent

        print("Initializing agent...")
        agent = ContentCreationAgent()
        print("[OK] Agent initialized successfully")

        print("\nGenerating sample content...")
        print("  Topic: 'Quick Python Tutorial'")
        print("  This may take 15-45 seconds...")

        result = agent.generate_content(
            video_topic="Quick Python Tutorial",
            save_to_file=False  # Don't save for quick test
        )

        print("\n[OK] Content generated successfully!")
        print("\nSample Results:")
        print(f"  Script length: {len(result['script'])} characters")
        print(f"  Thumbnail URL: {result['thumbnail_url'][:50]}...")
        print(f"  Recommended post time: {result['post_day']} at {result['post_time']}")

        return True

    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        print("\nTroubleshooting:")
        print("  1. Check that GEMINI_API_KEY is set correctly")
        print("  2. Check internet connection")
        print("  3. Check API rate limits")
        return False


def print_next_steps():
    """Print next steps for user"""
    print_header("NEXT STEPS")

    print("\n1. Basic Usage:")
    print("""
    from agent import ContentCreationAgent

    agent = ContentCreationAgent()
    result = agent.generate_content(video_topic="Your Topic Here")
    print(result['script'])
    """)

    print("\n2. Run Examples:")
    print("  python examples.py")

    print("\n3. Read Documentation:")
    print("  Check README.md for detailed usage guide")

    print("\n4. Customize Configuration:")
    print("  Edit .env file to customize default settings")

    print("\n5. Explore Advanced Features:")
    print("  - Different script tones (funny, informative, serious, casual)")
    print("  - Different thumbnail styles (cartoonish, realistic, minimalistic)")
    print("  - Multiple timezone support")
    print("  - Batch content generation")


def main():
    """Main quick start flow"""
    print_header("CONTENT CREATION AGENT - QUICK START")

    print("\nThis script will help you get started with the Content Creation Agent.")
    print("It will check your environment and run a basic test.\n")

    # Step 1: Check environment
    if not check_environment():
        print("\n[ERROR] Environment check failed!")
        print("\nPlease fix the issues above and run again.")
        return False

    # Step 2: Validate API keys
    if not validate_api_keys():
        print("\n[ERROR] API key validation failed!")
        return False

    # Step 3: Run basic test
    print("\nReady to run basic test? (This will generate sample content)")
    response = input("Continue? (y/n): ").strip().lower()

    if response == 'y':
        if not run_basic_test():
            return False
    else:
        print("Skipping basic test.")

    # Step 4: Show next steps
    print_next_steps()

    print_header("SETUP COMPLETE!")
    print("\n[SUCCESS] You're all set to use the Content Creation Agent!")
    print("\nStart with:")
    print("  python examples.py    # Run interactive examples")
    print("  python agent.py       # Run main agent")

    return True


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nQuick start interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        sys.exit(1)
