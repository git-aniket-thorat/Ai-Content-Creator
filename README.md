# Content Creation AI Agent using Crew AI

An intelligent AI agent that automates the content creation workflow for short videos. This agent generates video scripts, creates thumbnail images, and recommends optimal posting times using free APIs (Gemini and Pollinations).

## Features

✨ **Key Features:**

- 🎬 **Video Script Generation**: Generate engaging, platform-optimized scripts using Gemini API
- 🖼️ **AI Thumbnail Generation**: Create attractive thumbnails using Pollinations API
- 📅 **Smart Posting Schedule**: Calculate optimal posting times based on engagement heuristics
- 🎯 **Customizable Tones**: Choose from funny, informative, serious, or casual styles
- 🎨 **Multiple Thumbnail Styles**: Support for cartoonish, realistic, and minimalistic designs
- 🌍 **Timezone Support**: Generate schedules for different timezones
- 💾 **JSON Output**: Store results in structured JSON format
- ⚙️ **Error Handling**: Robust error handling with fallback mechanisms
- 🔧 **Configurable**: Easy environment variable configuration
- 📦 **Framework**: Built on Crew AI for orchestrating multiple agents

## Requirements

- Python 3.8 or higher
- Free Gemini API key (from [Google AI Studio](https://aistudio.google.com/app/apikey))
- Internet connection (for API calls)

## Installation

### 1. Clone or Download the Project

```bash
cd content_creation_agent
```

### 2. Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API keys:
```env
# Get your free Gemini API key from: https://aistudio.google.com/app/apikey
GEMINI_API_KEY=your_api_key_here

# Pollinations API (no key required for free tier)
POLLINATIONS_API_URL=https://api.pollinations.ai/v1

# Optional: Your timezone
USER_TIMEZONE=America/New_York
```

## Quick Start

### Basic Usage

```python
from agent import ContentCreationAgent

# Initialize the agent
agent = ContentCreationAgent()

# Generate content
result = agent.generate_content(
    video_topic="Python Programming Tips"
)

# Access results
print(result['script'])        # Generated video script
print(result['thumbnail_url']) # Thumbnail image URL
print(result['post_time'])    # Recommended posting time
```

### Run Examples

```bash
python examples.py
```

This will show a menu with 10 different examples including:
- Basic usage
- Custom tone and style
- Batch generation
- Timezone support
- Different thumbnail styles
- Script tone variations
- Error handling
- Interactive mode
- And more...

### Run the Main Agent

```bash
python agent.py
```

## Usage Guide

### 1. Initialize the Agent

```python
from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle

agent = ContentCreationAgent(
    script_tone=ScriptTone.CASUAL,        # Optional: funny, informative, serious, casual
    thumbnail_style=ThumbnailStyle.MINIMALISTIC,  # Optional: cartoonish, realistic, minimalistic
    timezone="America/New_York"           # Optional: any valid timezone
)
```

### 2. Generate Content

```python
result = agent.generate_content(
    video_topic="Your video topic here",
    target_audience_timezone="America/Los_Angeles",  # Optional: override default
    style_tone="funny",                   # Optional: override default
    thumbnail_style="cartoonish",         # Optional: override default
    save_to_file=True,                    # Optional: save to JSON file
    output_file="my_content.json"         # Optional: custom output file name
)
```

### 3. Access Results

```python
# The result is a dictionary with:
script = result['script']              # Full video script
thumbnail_url = result['thumbnail_url'] # URL to thumbnail image
post_time = result['post_time']        # Recommended time (HH:MM format)
post_day = result['post_day']          # Recommended day
metadata = result['metadata']           # Generation metadata
```

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required: Gemini API Key
GEMINI_API_KEY=your_api_key_here

# Optional: Pollinations API URL
POLLINATIONS_API_URL=https://api.pollinations.ai/v1

# Optional: Default timezone
USER_TIMEZONE=UTC

# Optional: Debug mode
DEBUG=False
```

### Script Tones

Choose the tone/style for your video scripts:

- **FUNNY**: Humorous, entertaining tone
- **INFORMATIVE**: Educational, fact-based tone
- **SERIOUS**: Professional, formal tone
- **CASUAL**: Relaxed, friendly tone

### Thumbnail Styles

Choose the visual style for generated thumbnails:

- **MINIMALISTIC**: Clean, simple design with minimal elements
- **REALISTIC**: Photorealistic, detailed imagery
- **CARTOONISH**: Illustrated, cartoon-style design

### Supported Timezones

The agent supports all standard IANA timezones. Common examples:

- `America/New_York` - Eastern Time
- `America/Los_Angeles` - Pacific Time
- `America/Chicago` - Central Time
- `Europe/London` - London Time
- `Europe/Paris` - Central European Time
- `Asia/Tokyo` - Japan Time
- `Asia/Singapore` - Singapore Time
- `Australia/Sydney` - Australian Eastern Time
- And 400+ more...

## Output Format

Results are returned as a dictionary and can be saved as JSON:

```json
{
  "script": "🎬 [HOOK]\nGrab attention immediately...\n📝 [MAIN CONTENT]\nDeliver key message...\n📢 [CTA]\nClear call-to-action...",
  "thumbnail_url": "https://api.pollinations.ai/v1/images/...",
  "post_time": "20:00",
  "post_day": "Tomorrow",
  "metadata": {
    "video_topic": "Python Programming Tips",
    "script_tone": "casual",
    "thumbnail_style": "minimalistic",
    "timezone": "America/New_York",
    "generated_at": "2024-11-19T10:30:45.123456"
  }
}
```

## Advanced Usage

### Batch Generation

Generate content for multiple topics:

```python
topics = [
    "Machine Learning Basics",
    "Web Development Trends",
    "Data Science Career Path"
]

agent = ContentCreationAgent()
results = []

for topic in topics:
    result = agent.generate_content(video_topic=topic, save_to_file=False)
    results.append(result)
```

### Custom Error Handling

```python
try:
    result = agent.generate_content(video_topic="My Topic")
except ValueError as e:
    print(f"Input validation error: {e}")
except RuntimeError as e:
    print(f"API error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

### Validate Configuration

```python
from config import APIConfig, get_config_status

# Validate API keys
try:
    APIConfig.validate_keys()
    print("✓ All required API keys are configured!")
except ValueError as e:
    print(f"✗ Configuration error: {e}")

# Get configuration status
status = get_config_status()
print(status)
```

## API Integration Details

### Gemini API

- **Free Tier**: 60 calls per minute
- **Usage**: Script generation using `gemini-pro` model
- **Cost**: Free (with usage limits)
- **Documentation**: [Google Generative AI API](https://ai.google.dev/docs)

### Pollinations API

- **Free Tier**: Unlimited image generation
- **Usage**: Thumbnail image generation
- **Cost**: Free
- **Documentation**: [Pollinations API](https://pollinations.ai)

### Crew AI Framework

- **Purpose**: Orchestrate multiple AI agents
- **Usage**: Coordinates script writer, thumbnail designer, and schedule planner agents
- **Documentation**: [Crew AI Framework](https://docs.crewai.io)

## Project Structure

```
content_creation_agent/
├── agent.py              # Main agent implementation with Crew AI
├── utils.py              # Utility functions for API integration
├── config.py             # Configuration and settings
├── examples.py           # Example usage scripts
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
└── README.md            # This file
```

## File Descriptions

### `agent.py`
- Main `ContentCreationAgent` class
- Crew AI orchestration
- Task definitions for script generation, thumbnail creation, and scheduling
- `generate_content()` method for end-to-end workflow

### `utils.py`
- Gemini API integration for script generation
- Pollinations API integration for thumbnail generation
- Posting schedule calculation logic
- Timezone validation
- Output formatting and JSON storage

### `config.py`
- API configuration (Gemini, Pollinations)
- Default agent settings
- Error handling configuration
- Feature flags
- Supported values (tones, styles, timezones)

### `examples.py`
- 10 different usage examples
- Interactive mode for user input
- Error handling demonstrations
- Batch generation examples

## Error Handling

The agent includes comprehensive error handling:

1. **API Failures**: Automatic fallback to placeholder services
2. **Invalid Input**: Validation with descriptive error messages
3. **Timezone Issues**: Fallback to UTC if timezone is invalid
4. **Timeout Handling**: Configurable timeouts with retry logic
5. **Logging**: Detailed logs saved to `content_agent.log`

## Troubleshooting

### Issue: "GEMINI_API_KEY not configured"

**Solution**: 
1. Get a free API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Add it to your `.env` file:
   ```env
   GEMINI_API_KEY=your_key_here
   ```

### Issue: "Invalid timezone"

**Solution**: Use a valid IANA timezone format:
```python
agent = ContentCreationAgent(timezone="America/New_York")  # ✓ Correct
agent = ContentCreationAgent(timezone="EST")               # ✗ Wrong
```

### Issue: "Pollinations API timeout"

**Solution**: The agent uses a fallback placeholder service. This is normal and the agent will continue working with placeholder thumbnails.

### Issue: Script generation is slow

**Solution**: This is normal for the free tier. Gemini API may take 10-30 seconds. Consider adding a progress indicator for user experience.

## API Response Delays

Due to free tier rate limits:

- **Script Generation**: 10-30 seconds per request
- **Thumbnail Generation**: 5-15 seconds per request
- **Total Time**: 15-45 seconds for full content generation

## Limitations

- **Gemini Free Tier**: 60 requests per minute limit
- **Pollinations Free Tier**: Best effort (no guaranteed SLA)
- **Script Length**: Optimized for ~100 words (20-30 seconds)
- **Thumbnail Resolution**: Default 1280x720 pixels
- **Timezone Support**: IANA timezone database (450+ timezones)

## Performance Considerations

- **Parallel Processing**: Tasks are executed sequentially to manage API rate limits
- **Caching**: Consider implementing caching for frequently requested topics
- **Batch Operations**: Use batch generation for multiple topics to save time

## Contributing

Contributions are welcome! Please feel free to:

1. Submit bug reports
2. Propose new features
3. Improve documentation
4. Add more examples
5. Optimize performance

## License

This project is open-source and available for educational and commercial use.

## Support

For issues or questions:

1. Check the troubleshooting section
2. Review example files for usage patterns
3. Enable debug mode in `.env` for detailed logging
4. Check `content_agent.log` for error details

## Roadmap

Future enhancements:

- [ ] Multi-language script generation
- [ ] Voice-over generation integration
- [ ] Subtitle generation
- [ ] Video editing automation
- [ ] Analytics and engagement tracking
- [ ] Batch API support for faster processing
- [ ] Web UI dashboard
- [ ] Integration with popular platforms (YouTube, TikTok, Instagram)

## Changelog

### Version 1.0.0 (November 2024)
- Initial release
- Script generation using Gemini API
- Thumbnail generation using Pollinations API
- Posting schedule calculation
- Crew AI framework integration
- Comprehensive error handling
- 10 example usage scripts
- Full documentation

## Disclaimer

This tool uses free tier APIs which may have rate limits and occasional unavailability. For production use, consider:

- Upgrading to paid API tiers
- Implementing caching mechanisms
- Adding queue management for batch operations
- Setting up monitoring and alerting

## FAQ

**Q: Can I use this commercially?**
A: Yes, the code is available for both educational and commercial use. However, ensure you comply with the terms of service for Gemini API and Pollinations API.

**Q: How do I get a Gemini API key?**
A: Visit [Google AI Studio](https://aistudio.google.com/app/apikey) and create a free account. Your API key will be instantly available.

**Q: Is Pollinations API free?**
A: Yes, Pollinations offers free image generation without requiring an API key.

**Q: Can I run this without internet?**
A: No, the agent requires internet connectivity to access external APIs.

**Q: How accurate are the posting time recommendations?**
A: The recommendations are based on general engagement heuristics and may vary based on your specific audience. Monitor analytics to optimize further.

**Q: Can I modify the agents and tasks?**
A: Yes! The `agent.py` file is fully customizable. You can modify the agent roles, goals, and tasks to suit your needs.

## Contact

For questions or feedback, please reach out or open an issue in the repository.

---

**Happy content creating! 🚀**
