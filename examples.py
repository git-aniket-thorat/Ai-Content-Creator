"""
Example Usage Scripts for Content Creation Agent

This module demonstrates various ways to use the Content Creation Agent.

Author: AI Content Creator
Version: 1.0.0
"""

import json
from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle


# ============================================
# EXAMPLE 1: Basic Usage
# ============================================

def example_basic_usage():
    """
    Basic example: Generate content with default settings.
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60)

    try:
        # Initialize the agent
        agent = ContentCreationAgent()

        # Generate content
        result = agent.generate_content(
            video_topic="Python Programming Tips for Beginners"
        )

        # Display results
        print("\n✓ Content Generated Successfully!\n")
        print(f"Script:\n{result['script']}\n")
        print(f"Thumbnail URL: {result['thumbnail_url']}\n")
        print(f"Recommended Post Time: {result['post_day']} at {result['post_time']}\n")

    except Exception as e:
        print(f"Error: {str(e)}")


# ============================================
# EXAMPLE 2: Custom Tone and Style
# ============================================

def example_custom_tone_style():
    """
    Example: Generate content with custom tone and thumbnail style.
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Custom Tone and Style")
    print("="*60)

    try:
        # Initialize with custom settings
        agent = ContentCreationAgent(
            script_tone=ScriptTone.FUNNY,
            thumbnail_style=ThumbnailStyle.CARTOONISH,
            timezone="America/Los_Angeles"
        )

        # Generate content
        result = agent.generate_content(
            video_topic="Funny Coding Fails"
        )

        print("\n✓ Content Generated Successfully!\n")
        print(f"Script:\n{result['script']}\n")
        print(f"Thumbnail URL: {result['thumbnail_url']}\n")
        print(f"Recommended Post Time: {result['post_day']} at {result['post_time']}\n")

    except Exception as e:
        print(f"Error: {str(e)}")


# ============================================
# EXAMPLE 3: Multiple Topics
# ============================================

def example_batch_generation():
    """
    Example: Generate content for multiple video topics.
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: Batch Content Generation")
    print("="*60)

    topics = [
        "Machine Learning Basics",
        "Web Development Trends 2024",
        "Data Science Career Path"
    ]

    agent = ContentCreationAgent(
        script_tone=ScriptTone.INFORMATIVE,
        timezone="America/New_York"
    )

    results = []

    for i, topic in enumerate(topics, 1):
        print(f"\n[{i}/{len(topics)}] Generating content for: {topic}")

        try:
            result = agent.generate_content(
                video_topic=topic,
                save_to_file=False  # Don't save individual files
            )
            results.append(result)
            print(f"✓ Generated successfully!")

        except Exception as e:
            print(f"✗ Error: {str(e)}")

    # Save all results to a single file
    if results:
        with open("batch_results.json", "w") as f:
            json.dump(results, f, indent=2)
        print(f"\n✓ All {len(results)} results saved to batch_results.json")


# ============================================
# EXAMPLE 4: Custom Timezone
# ============================================

def example_timezone_support():
    """
    Example: Generate content with different timezone recommendations.
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Timezone Support")
    print("="*60)

    timezones = [
        "America/New_York",
        "Europe/London",
        "Asia/Tokyo"
    ]

    topic = "Tech News Update"

    for tz in timezones:
        print(f"\nGenerating for timezone: {tz}")

        try:
            agent = ContentCreationAgent(timezone=tz)
            result = agent.generate_content(
                video_topic=topic,
                save_to_file=False
            )

            print(f"  Recommended Post Time: {result['post_day']} at {result['post_time']}")

        except Exception as e:
            print(f"  Error: {str(e)}")


# ============================================
# EXAMPLE 5: Different Thumbnail Styles
# ============================================

def example_thumbnail_styles():
    """
    Example: Generate thumbnails with different styles.
    """
    print("\n" + "="*60)
    print("EXAMPLE 5: Thumbnail Styles")
    print("="*60)

    topic = "AI and Automation"
    styles = [
        ThumbnailStyle.MINIMALISTIC,
        ThumbnailStyle.REALISTIC,
        ThumbnailStyle.CARTOONISH
    ]

    for style in styles:
        print(f"\nGenerating {style.value} style thumbnail...")

        try:
            agent = ContentCreationAgent(thumbnail_style=style)
            result = agent.generate_content(
                video_topic=topic,
                save_to_file=False
            )

            print(f"  ✓ Thumbnail: {result['thumbnail_url']}")

        except Exception as e:
            print(f"  Error: {str(e)}")


# ============================================
# EXAMPLE 6: Script Tone Variations
# ============================================

def example_script_tones():
    """
    Example: Generate scripts with different tones.
    """
    print("\n" + "="*60)
    print("EXAMPLE 6: Script Tone Variations")
    print("="*60)

    topic = "Healthy Eating Habits"
    tones = [
        ScriptTone.FUNNY,
        ScriptTone.INFORMATIVE,
        ScriptTone.SERIOUS,
        ScriptTone.CASUAL
    ]

    for tone in tones:
        print(f"\nGenerating {tone.value} tone script...")

        try:
            agent = ContentCreationAgent(script_tone=tone)
            result = agent.generate_content(
                video_topic=topic,
                save_to_file=False
            )

            print(f"  ✓ Script preview (first 100 chars):")
            print(f"    {result['script'][:100]}...\n")

        except Exception as e:
            print(f"  Error: {str(e)}")


# ============================================
# EXAMPLE 7: Save Output in Different Formats
# ============================================

def example_output_formats():
    """
    Example: Save content in different formats.
    """
    print("\n" + "="*60)
    print("EXAMPLE 7: Output Formats")
    print("="*60)

    topic = "Digital Marketing Strategy"

    try:
        agent = ContentCreationAgent()
        result = agent.generate_content(
            video_topic=topic,
            save_to_file=True,
            output_file="content_output.json"
        )

        print("\n✓ Content saved to content_output.json")

        # Display JSON output
        print("\nJSON Output Format:")
        print(json.dumps(result, indent=2))

    except Exception as e:
        print(f"Error: {str(e)}")


# ============================================
# EXAMPLE 8: Error Handling
# ============================================

def example_error_handling():
    """
    Example: Demonstrate error handling and recovery.
    """
    print("\n" + "="*60)
    print("EXAMPLE 8: Error Handling")
    print("="*60)

    agent = ContentCreationAgent()

    # Test case 1: Empty topic
    print("\nTest 1: Empty topic")
    try:
        result = agent.generate_content(video_topic="")
    except ValueError as e:
        print(f"  ✓ Caught expected error: {str(e)}")

    # Test case 2: Invalid tone
    print("\nTest 2: Invalid tone")
    try:
        result = agent.generate_content(
            video_topic="Valid Topic",
            style_tone="invalid_tone"
        )
    except ValueError as e:
        print(f"  ✓ Caught expected error: {str(e)}")

    # Test case 3: Invalid timezone
    print("\nTest 3: Invalid timezone")
    try:
        agent = ContentCreationAgent(timezone="Invalid/Timezone")
    except ValueError as e:
        print(f"  ✓ Caught expected error: {str(e)}")

    print("\n✓ Error handling examples complete!")


# ============================================
# EXAMPLE 9: Interactive Mode
# ============================================

def example_interactive_mode():
    """
    Example: Interactive mode where user provides input.
    """
    print("\n" + "="*60)
    print("EXAMPLE 9: Interactive Mode")
    print("="*60)

    try:
        # Get user input
        video_topic = input("\nEnter video topic: ").strip()
        if not video_topic:
            print("Topic cannot be empty!")
            return

        timezone_input = input("Enter timezone (default: UTC): ").strip()
        timezone = timezone_input if timezone_input else "UTC"

        tone_input = input("Enter script tone (funny/informative/serious/casual): ").strip().lower()
        tone = tone_input if tone_input in ["funny", "informative", "serious", "casual"] else "casual"

        # Initialize and generate
        print("\n⏳ Generating content...")
        agent = ContentCreationAgent(
            script_tone=ScriptTone(tone),
            timezone=timezone
        )

        result = agent.generate_content(video_topic=video_topic)

        # Display results
        print("\n" + "="*60)
        print("GENERATED CONTENT")
        print("="*60)
        print(f"\n📝 Script:\n{result['script']}\n")
        print(f"🖼️  Thumbnail URL: {result['thumbnail_url']}\n")
        print(f"📅 Recommended Post Time: {result['post_day']} at {result['post_time']}\n")
        print("="*60)

    except KeyboardInterrupt:
        print("\n\nInterrupted by user.")
    except Exception as e:
        print(f"Error: {str(e)}")


# ============================================
# EXAMPLE 10: Advanced Configuration
# ============================================

def example_advanced_configuration():
    """
    Example: Advanced configuration with custom settings.
    """
    print("\n" + "="*60)
    print("EXAMPLE 10: Advanced Configuration")
    print("="*60)

    try:
        # Create agent with all custom settings
        agent = ContentCreationAgent(
            script_tone=ScriptTone.SERIOUS,
            thumbnail_style=ThumbnailStyle.REALISTIC,
            timezone="Europe/Paris"
        )

        # Generate content with detailed output
        result = agent.generate_content(
            video_topic="Artificial Intelligence: The Future of Work",
            save_to_file=True,
            output_file="advanced_output.json"
        )

        # Process and display results
        print("\n✓ Generation complete! Full metadata:")
        for key, value in result.get("metadata", {}).items():
            print(f"  • {key}: {value}")

        print("\n✓ Results saved to advanced_output.json")

    except Exception as e:
        print(f"Error: {str(e)}")


# ============================================
# Main Menu
# ============================================

def main():
    """
    Main menu to run different examples.
    """
    examples = {
        "1": ("Basic Usage", example_basic_usage),
        "2": ("Custom Tone and Style", example_custom_tone_style),
        "3": ("Batch Generation", example_batch_generation),
        "4": ("Timezone Support", example_timezone_support),
        "5": ("Thumbnail Styles", example_thumbnail_styles),
        "6": ("Script Tone Variations", example_script_tones),
        "7": ("Output Formats", example_output_formats),
        "8": ("Error Handling", example_error_handling),
        "9": ("Interactive Mode", example_interactive_mode),
        "10": ("Advanced Configuration", example_advanced_configuration),
    }

    print("\n" + "="*60)
    print("CONTENT CREATION AGENT - EXAMPLES")
    print("="*60)
    print("\nSelect an example to run:")

    for key, (name, _) in examples.items():
        print(f"  {key}. {name}")

    print("  0. Exit")

    choice = input("\nEnter your choice (0-10): ").strip()

    if choice == "0":
        print("Exiting...")
        return

    if choice in examples:
        name, func = examples[choice]
        print(f"\nRunning: {name}")
        try:
            func()
        except Exception as e:
            print(f"\nError running example: {str(e)}")
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
