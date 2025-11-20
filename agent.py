"""
Content Creation AI Agent using Crew AI Framework

This module implements an AI agent that automates the content creation workflow for short videos.
The agent generates:
1. Video scripts (using Gemini API)
2. Video thumbnails (using Pollinations API)
3. Optimal posting schedules (using heuristics)

Author: AI Content Creator
Version: 1.0.0
"""

import json
import os
import logging
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from enum import Enum

from crewai import Agent, Task, Crew
from dotenv import load_dotenv

from utils import (
    generate_video_script,
    generate_thumbnail,
    calculate_posting_schedule,
    validate_timezone,
    save_output_to_json,
)
from security import validate_api_key, sanitize_input, SecurityConfig

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ScriptTone(Enum):
    """Enum for available script tones/styles"""
    FUNNY = "funny"
    INFORMATIVE = "informative"
    SERIOUS = "serious"
    CASUAL = "casual"


class ThumbnailStyle(Enum):
    """Enum for available thumbnail styles"""
    CARTOONISH = "cartoonish"
    REALISTIC = "realistic"
    MINIMALISTIC = "minimalistic"


class ContentCreationAgent:
    """
    Main AI Agent class that orchestrates the content creation workflow using Crew AI.
    
    This agent:
    - Generates video scripts based on topics
    - Creates thumbnail images
    - Calculates optimal posting times
    - Outputs all results in JSON format
    """

    def __init__(
        self,
        script_tone: ScriptTone = ScriptTone.CASUAL,
        thumbnail_style: ThumbnailStyle = ThumbnailStyle.MINIMALISTIC,
        timezone: str = "UTC"
    ):
        """
        Initialize the Content Creation Agent.

        Args:
            script_tone: Tone/style for generated scripts (default: CASUAL)
            thumbnail_style: Style for generated thumbnails (default: MINIMALISTIC)
            timezone: User's timezone for posting schedule (default: UTC)

        Raises:
            ValueError: If timezone is invalid or required API keys are missing
        """
        self.script_tone = script_tone
        self.thumbnail_style = thumbnail_style
        self.timezone = timezone

        # Validate timezone
        if not validate_timezone(timezone):
            raise ValueError(f"Invalid timezone: {timezone}")

        # Verify required API keys
        self._verify_api_keys()
        
        # Validate timezone input
        timezone = sanitize_input(timezone, max_length=50)

        logger.info(f"Initialized ContentCreationAgent with tone={script_tone.value}, "
                   f"thumbnail_style={thumbnail_style.value}, timezone={timezone}")

    def _verify_api_keys(self):
        """
        Verify that required API keys are configured.

        Raises:
            ValueError: If required API keys are missing
        """
        gemini_key = os.getenv("GEMINI_API_KEY")
        if not gemini_key:
            raise ValueError(
                "GEMINI_API_KEY environment variable not set. "
                "Please configure it in your .env file."
            )
        
        # Validate API key format
        if not validate_api_key(gemini_key, "gemini"):
            raise ValueError(
                "GEMINI_API_KEY appears to be invalid. "
                "Please check your API key format."
            )
        
        logger.info("✓ GEMINI_API_KEY configured and validated")

    def create_crew(self, video_topic: str = "the video") -> Crew:
        """
        Create and configure the Crew AI crew with agents and tasks.

        Args:
            video_topic: The video topic for task descriptions

        Returns:
            Crew: Configured Crew object with agents and tasks

        This method sets up:
        - Script Writer Agent: Generates video scripts using Gemini API
        - Thumbnail Designer Agent: Creates thumbnails using Pollinations API
        - Schedule Planner Agent: Calculates optimal posting times
        """
        # ============================================
        # AGENT 1: Script Writer Agent
        # ============================================
        script_writer_agent = Agent(
            role="Video Script Writer",
            goal=(
                "Create engaging, clear, and compelling video scripts optimized for "
                "short video formats (TikTok, YouTube Shorts, Instagram Reels). "
                f"The scripts should be {self.script_tone.value} in tone and include "
                "an engaging intro, main content, and a strong call-to-action (CTA)."
            ),
            backstory=(
                "You are an expert content creator with years of experience writing "
                "viral short-form video scripts. You understand audience engagement, "
                "storytelling, and how to capture attention in the first 3 seconds. "
                "You know the nuances of different platforms and how to optimize "
                "scripts for maximum viewer retention."
            ),
            verbose=True,
            allow_delegation=False,
        )

        # ============================================
        # AGENT 2: Thumbnail Designer Agent
        # ============================================
        thumbnail_designer_agent = Agent(
            role="Thumbnail Designer",
            goal=(
                "Create visually engaging and eye-catching thumbnail images that "
                "accurately represent the video content and encourage clicks. "
                f"The thumbnails should follow a {self.thumbnail_style.value} style "
                "and include clear visual hierarchy and compelling colors."
            ),
            backstory=(
                "You are a professional graphic designer specializing in creating "
                "high-converting video thumbnails. You understand color psychology, "
                "visual hierarchy, and what makes thumbnails stand out in feeds. "
                "You've designed thousands of thumbnails that have generated millions "
                "of views and clicks."
            ),
            verbose=True,
            allow_delegation=False,
        )

        # ============================================
        # AGENT 3: Schedule Planner Agent
        # ============================================
        schedule_planner_agent = Agent(
            role="Social Media Schedule Planner",
            goal=(
                "Determine the optimal date and time to post the video for maximum "
                "engagement based on audience behavior patterns and timezone considerations. "
                f"Consider the user's timezone ({self.timezone}) when making recommendations."
            ),
            backstory=(
                "You are a social media strategist with deep knowledge of audience "
                "engagement patterns across different platforms and time zones. "
                "You understand when different demographics are most active and how to "
                "maximize reach and engagement through strategic posting times."
            ),
            verbose=True,
            allow_delegation=False,
        )

        # ============================================
        # TASK 1: Generate Video Script
        # ============================================
        script_generation_task = Task(
            description=(
                f"Generate a detailed video script for the topic: '{video_topic}'\n"
                f"Script tone: {self.script_tone.value}\n"
                "The script should include:\n"
                "1. Hook/Intro (5-10 seconds): Grab attention immediately\n"
                "2. Main Content (40-45 seconds): Deliver detailed information with examples\n"
                "3. CTA (5-10 seconds): Strong call-to-action with clear next steps\n"
                "Format the script as a clear narrative that can be read aloud.\n"
                "Ensure the script is engaging, clear, and suitable for short video formats."
            ),
            expected_output=(
                "A complete video script with clearly marked sections: [HOOK], [MAIN CONTENT], "
                "and [CTA]. The script should be ready to be read by a voiceover artist or "
                "content creator."
            ),
            agent=script_writer_agent,
        )

        # ============================================
        # TASK 2: Generate Thumbnail
        # ============================================
        thumbnail_generation_task = Task(
            description=(
                "Generate an attractive and engaging thumbnail image for a video about: "
                f"'{video_topic}'\n"
                f"Thumbnail style: {self.thumbnail_style.value}\n"
                "The thumbnail should:\n"
                "1. Be visually engaging and attention-grabbing\n"
                "2. Accurately represent the video topic\n"
                "3. Use clear, contrasting colors\n"
                "4. Be readable even at small sizes\n"
                "5. Encourage viewers to click"
            ),
            expected_output=(
                "A URL link to the generated thumbnail image. The image should be ready "
                "to use immediately on social media platforms."
            ),
            agent=thumbnail_designer_agent,
        )

        # ============================================
        # TASK 3: Calculate Posting Schedule
        # ============================================
        schedule_planning_task = Task(
            description=(
                f"Recommend the optimal day and time to post a video about '{video_topic}' "
                f"for a user in the {self.timezone} timezone.\n"
                "Provide recommendations based on:\n"
                "1. Best engagement times for short-form video content\n"
                "2. User's timezone\n"
                "3. Platform-specific optimal posting times\n"
                "Consider that weekday engagement peaks at 7-9 PM local time, "
                "and weekend engagement peaks at 12-3 PM local time."
            ),
            expected_output=(
                "A clear recommendation including:\n"
                "1. Recommended day (next weekday or weekend)\n"
                "2. Recommended time in 24-hour format (HH:MM)\n"
                "3. Brief explanation of why this time is optimal\n"
                "4. Alternative posting times if the primary time doesn't work"
            ),
            agent=schedule_planner_agent,
        )

        # ============================================
        # Create and return the Crew
        # ============================================
        crew = Crew(
            agents=[script_writer_agent, thumbnail_designer_agent, schedule_planner_agent],
            tasks=[script_generation_task, thumbnail_generation_task, schedule_planning_task],
            verbose=True,
        )

        return crew

    def generate_content(
        self,
        video_topic: str,
        target_audience_timezone: str = None,
        style_tone: Optional[str] = None,
        thumbnail_style: Optional[str] = None,
        save_to_file: bool = True,
        output_file: str = "content_output.json"
    ) -> Dict[str, Any]:
        """
        Generate complete content including script, thumbnail, and posting schedule.

        Args:
            video_topic: The topic or title of the video
            target_audience_timezone: Timezone for posting schedule (overrides default)
            style_tone: Script tone (overrides default)
            thumbnail_style: Thumbnail style (overrides default)
            save_to_file: Whether to save output to JSON file
            output_file: Path to output JSON file

        Returns:
            Dict containing:
            - script: Generated video script
            - thumbnail_url: URL to generated thumbnail
            - post_time: Recommended posting time
            - metadata: Additional information

        Raises:
            ValueError: If input validation fails
            RuntimeError: If API calls fail
        """
            # Validate input
        if not video_topic or not isinstance(video_topic, str):
            raise ValueError("video_topic must be a non-empty string")

        if not video_topic.strip():
            raise ValueError("video_topic cannot be empty or whitespace")
            
        # Sanitize video topic
        video_topic = sanitize_input(video_topic, SecurityConfig.MAX_TOPIC_LENGTH)

        logger.info(f"Starting content generation for topic: {video_topic}")

        # Update configuration if provided
        if style_tone:
            style_tone = style_tone.strip().lower()
            try:
                self.script_tone = ScriptTone(style_tone)
            except ValueError:
                raise ValueError(f"Invalid style_tone: {style_tone}. "
                               f"Must be one of {[t.value for t in ScriptTone]}")

        if thumbnail_style:
            thumbnail_style = thumbnail_style.strip().lower()
            try:
                self.thumbnail_style = ThumbnailStyle(thumbnail_style)
            except ValueError:
                raise ValueError(f"Invalid thumbnail_style: {thumbnail_style}. "
                               f"Must be one of {[t.value for t in ThumbnailStyle]}")

        if target_audience_timezone:
            target_audience_timezone = target_audience_timezone.strip()
            if not validate_timezone(target_audience_timezone):
                raise ValueError(f"Invalid timezone: {target_audience_timezone}")
            self.timezone = target_audience_timezone

        # Create the crew with the video topic
        crew = self.create_crew(video_topic=video_topic)

        try:
            # ============================================
            # STEP 1: Generate Video Script
            # ============================================
            logger.info("Generating video script...")
            script_result = generate_video_script(
                video_topic=video_topic,
                tone=self.script_tone.value,
                max_words=200
            )
            script = script_result.get("script", "")
            logger.info("✓ Video script generated successfully")

            # ============================================
            # STEP 2: Generate Thumbnail
            # ============================================
            logger.info("Generating thumbnail image...")
            thumbnail_result = generate_thumbnail(
                topic=video_topic,
                style=self.thumbnail_style.value,
                width=1280,
                height=720,
                script_content=script
            )
            thumbnail_url = thumbnail_result.get("thumbnail_url", "")
            logger.info(f"✓ Thumbnail generated: {thumbnail_url}")

            # ============================================
            # STEP 3: Calculate Posting Schedule
            # ============================================
            logger.info("Calculating optimal posting schedule...")
            schedule_result = calculate_posting_schedule(
                timezone=self.timezone,
                is_weekend=False  # Default to weekday
            )
            post_time = schedule_result.get("post_time", "")
            post_day = schedule_result.get("post_day", "")
            logger.info(f"✓ Optimal posting time: {post_day} at {post_time}")

            # ============================================
            # STEP 4: Compile Results
            # ============================================
            output = {
                "script": script,
                "thumbnail_url": thumbnail_url,
                "post_time": post_time,
                "post_day": post_day,
                "metadata": {
                    "video_topic": video_topic,
                    "script_tone": self.script_tone.value,
                    "thumbnail_style": self.thumbnail_style.value,
                    "timezone": self.timezone,
                    "generated_at": datetime.now().isoformat(),
                }
            }

            # ============================================
            # STEP 5: Save to File (if requested)
            # ============================================
            if save_to_file:
                save_output_to_json(output, output_file)
                logger.info(f"✓ Output saved to {output_file}")
            else:
                logger.info("✓ Content generation complete (not saved to file)")

            return output

        except Exception as e:
            logger.error(f"Error during content generation: {str(e)}")
            raise RuntimeError(f"Content generation failed: {str(e)}")


def main():
    """
    Main entry point for the Content Creation Agent.
    Demonstrates basic usage of the agent.
    """
    try:
        # ============================================
        # Initialize the Agent
        # ============================================
        agent = ContentCreationAgent(
            script_tone=ScriptTone.CASUAL,
            thumbnail_style=ThumbnailStyle.MINIMALISTIC,
            timezone="America/New_York"
        )

        # ============================================
        # Generate Content
        # ============================================
        video_topic = "How to Master Python Programming in 30 Days"
        
        result = agent.generate_content(
            video_topic=video_topic,
            save_to_file=True,
            output_file="generated_content.json"
        )

        # ============================================
        # Display Results
        # ============================================
        print("\n" + "="*60)
        print("CONTENT GENERATION COMPLETE")
        print("="*60)
        print(f"\nVideo Topic: {video_topic}")
        print(f"\nGenerated Script:\n{'-'*40}")
        print(result['script'])
        print(f"\n{'-'*40}")
        print(f"\nThumbnail URL: {result['thumbnail_url']}")
        print(f"Recommended Post Time: {result['post_day']} at {result['post_time']}")
        print("\n" + "="*60)

    except Exception as e:
        logger.error(f"Fatal error in main: {str(e)}")
        print(f"Error: {str(e)}")
        exit(1)


if __name__ == "__main__":
    main()
