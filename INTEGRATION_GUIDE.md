"""
Integration Guide for Content Creation Agent

This document provides detailed information on how to integrate the
Content Creation Agent into existing systems and workflows.

Author: AI Content Creator
Version: 1.0.0
"""

# ============================================
# INTEGRATION WITH EXISTING SYSTEMS
# ============================================

"""
This guide covers:

1. Integrating with web applications (Flask, Django, FastAPI)
2. Integrating with scheduled tasks (Celery, APScheduler)
3. Using the agent as a library/module
4. Custom extensions and plugins
5. Database integration
6. Error recovery and logging
7. Performance optimization
8. Scaling considerations

"""


# ============================================
# 1. FLASK WEB APPLICATION INTEGRATION
# ============================================

"""
Example: Flask Web App Integration

This example shows how to integrate the Content Creation Agent
into a Flask web application.

File: web_app.py
"""

FLASK_EXAMPLE = """
from flask import Flask, request, jsonify
from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle
import logging

app = Flask(__name__)

# Initialize agent at startup
agent = ContentCreationAgent(
    script_tone=ScriptTone.CASUAL,
    thumbnail_style=ThumbnailStyle.MINIMALISTIC
)

@app.route('/api/generate-content', methods=['POST'])
def generate_content():
    '''Generate content via REST API'''
    try:
        data = request.json
        topic = data.get('topic')
        
        if not topic:
            return jsonify({'error': 'Topic required'}), 400
        
        # Generate content
        result = agent.generate_content(
            video_topic=topic,
            style_tone=data.get('tone', 'casual'),
            thumbnail_style=data.get('thumbnail_style', 'minimalistic'),
            target_audience_timezone=data.get('timezone', 'UTC'),
            save_to_file=False
        )
        
        return jsonify(result), 200
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        logging.error(f"Error: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/batch-generate', methods=['POST'])
def batch_generate():
    '''Generate content for multiple topics'''
    try:
        data = request.json
        topics = data.get('topics', [])
        results = []
        
        for topic in topics:
            result = agent.generate_content(
                video_topic=topic,
                save_to_file=False
            )
            results.append(result)
        
        return jsonify({'results': results}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
"""


# ============================================
# 2. FASTAPI INTEGRATION
# ============================================

FASTAPI_EXAMPLE = """
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle
import logging

app = FastAPI(title="Content Creation Agent API")

agent = ContentCreationAgent()

class GenerateContentRequest(BaseModel):
    topic: str
    tone: str = "casual"
    thumbnail_style: str = "minimalistic"
    timezone: str = "UTC"

@app.post("/api/generate-content")
async def generate_content(request: GenerateContentRequest):
    '''Generate content via FastAPI endpoint'''
    try:
        result = agent.generate_content(
            video_topic=request.topic,
            style_tone=request.tone,
            thumbnail_style=request.thumbnail_style,
            target_audience_timezone=request.timezone,
            save_to_file=False
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logging.error(f"Error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/api/health")
async def health_check():
    '''Health check endpoint'''
    return {"status": "healthy"}
"""


# ============================================
# 3. CELERY TASK QUEUE INTEGRATION
# ============================================

CELERY_EXAMPLE = """
from celery import Celery
from agent import ContentCreationAgent
import logging

# Configure Celery
app = Celery('content_agent')
app.config_from_object('celeryconfig')

# Initialize agent
agent = ContentCreationAgent()

@app.task(name='generate_content_task')
def generate_content_task(video_topic, tone='casual', 
                         thumbnail_style='minimalistic', timezone='UTC'):
    '''Async task to generate content'''
    try:
        result = agent.generate_content(
            video_topic=video_topic,
            style_tone=tone,
            thumbnail_style=thumbnail_style,
            target_audience_timezone=timezone,
            save_to_file=True,
            output_file=f"content_{video_topic.replace(' ', '_')}.json"
        )
        return {
            'status': 'success',
            'result': result
        }
    except Exception as e:
        logging.error(f"Task error: {e}")
        return {
            'status': 'error',
            'error': str(e)
        }

@app.task(name='batch_generate_content')
def batch_generate_content(topics, tone='casual'):
    '''Batch content generation as async task'''
    results = []
    for topic in topics:
        result = generate_content_task.delay(topic, tone)
        results.append(result)
    return results
"""


# ============================================
# 4. DJANGO INTEGRATION
# ============================================

DJANGO_EXAMPLE = """
# models.py
from django.db import models

class ContentGeneration(models.Model):
    TONE_CHOICES = [
        ('funny', 'Funny'),
        ('informative', 'Informative'),
        ('serious', 'Serious'),
        ('casual', 'Casual'),
    ]
    
    topic = models.CharField(max_length=500)
    tone = models.CharField(max_length=20, choices=TONE_CHOICES)
    script = models.TextField()
    thumbnail_url = models.URLField()
    post_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

# views.py
from django.http import JsonResponse
from agent import ContentCreationAgent

def generate_content_view(request):
    if request.method == 'POST':
        topic = request.POST.get('topic')
        tone = request.POST.get('tone', 'casual')
        
        agent = ContentCreationAgent()
        result = agent.generate_content(
            video_topic=topic,
            style_tone=tone,
            save_to_file=False
        )
        
        # Save to database
        content = ContentGeneration.objects.create(
            topic=topic,
            tone=tone,
            script=result['script'],
            thumbnail_url=result['thumbnail_url'],
            post_time=result['post_time']
        )
        
        return JsonResponse({
            'success': True,
            'id': content.id,
            'result': result
        })
"""


# ============================================
# 5. DATABASE INTEGRATION
# ============================================

DB_EXAMPLE = """
import sqlite3
import json
from datetime import datetime

class ContentDatabase:
    '''Simple SQLite database for storing generated content'''
    
    def __init__(self, db_file='content_generation.db'):
        self.db_file = db_file
        self.init_db()
    
    def init_db(self):
        '''Initialize database schema'''
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute('''
            CREATE TABLE IF NOT EXISTS content_generations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                script TEXT NOT NULL,
                thumbnail_url TEXT,
                post_time TEXT,
                metadata TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'pending'
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_content(self, topic, script, thumbnail_url, 
                    post_time, metadata=None):
        '''Save generated content to database'''
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute('''
            INSERT INTO content_generations 
            (topic, script, thumbnail_url, post_time, metadata)
            VALUES (?, ?, ?, ?, ?)
        ''', (topic, script, thumbnail_url, post_time, 
              json.dumps(metadata)))
        
        conn.commit()
        content_id = c.lastrowid
        conn.close()
        
        return content_id
    
    def get_content(self, content_id):
        '''Retrieve content from database'''
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute('SELECT * FROM content_generations WHERE id = ?', 
                 (content_id,))
        row = c.fetchone()
        conn.close()
        
        if row:
            return {
                'id': row[0],
                'topic': row[1],
                'script': row[2],
                'thumbnail_url': row[3],
                'post_time': row[4],
                'metadata': json.loads(row[5]) if row[5] else None,
                'created_at': row[6],
                'status': row[7]
            }
        return None
"""


# ============================================
# 6. SCHEDULED TASK INTEGRATION (APScheduler)
# ============================================

SCHEDULER_EXAMPLE = """
from apscheduler.schedulers.background import BackgroundScheduler
from agent import ContentCreationAgent
import logging

def scheduled_content_generation():
    '''Generate content on a schedule'''
    agent = ContentCreationAgent()
    
    topics = [
        "AI and Machine Learning",
        "Web Development Trends",
        "Python Programming Tips"
    ]
    
    for topic in topics:
        try:
            result = agent.generate_content(
                video_topic=topic,
                save_to_file=True,
                output_file=f"scheduled_{topic.replace(' ', '_')}.json"
            )
            logging.info(f"Scheduled generation completed for: {topic}")
        except Exception as e:
            logging.error(f"Scheduled task failed for {topic}: {e}")

# Initialize scheduler
scheduler = BackgroundScheduler()

# Run content generation daily at 9 AM
scheduler.add_job(
    scheduled_content_generation,
    'cron',
    hour=9,
    minute=0,
    id='daily_content_generation'
)

scheduler.start()
"""


# ============================================
# 7. CUSTOM EXTENSION EXAMPLE
# ============================================

CUSTOM_EXTENSION_EXAMPLE = """
from agent import ContentCreationAgent
from typing import Dict, Any

class EnhancedContentAgent(ContentCreationAgent):
    '''Extended agent with additional features'''
    
    def generate_with_seo(self, video_topic: str) -> Dict[str, Any]:
        '''Generate content with SEO optimization'''
        result = self.generate_content(video_topic=video_topic)
        
        # Add SEO metadata
        result['seo_tags'] = self._generate_seo_tags(video_topic)
        result['seo_description'] = self._generate_seo_description(
            result['script']
        )
        
        return result
    
    def _generate_seo_tags(self, topic: str) -> list:
        '''Generate SEO tags for the topic'''
        # Simple tag generation (implement as needed)
        tags = [
            topic.lower(),
            'video',
            'short-form',
            'content'
        ]
        return tags
    
    def _generate_seo_description(self, script: str) -> str:
        '''Generate SEO description from script'''
        words = script.split()
        description = ' '.join(words[:20]) + '...'
        return description
    
    def generate_with_hashtags(self, video_topic: str) -> Dict[str, Any]:
        '''Generate content with relevant hashtags'''
        result = self.generate_content(video_topic=video_topic)
        
        # Add hashtags
        result['hashtags'] = [
            '#' + word.replace(' ', '') 
            for word in video_topic.split()[:3]
        ]
        
        return result

# Usage
enhanced_agent = EnhancedContentAgent()
result = enhanced_agent.generate_with_seo("Python Tips")
print(result['seo_tags'])
print(result['seo_description'])
"""


# ============================================
# 8. ERROR RECOVERY AND LOGGING
# ============================================

LOGGING_EXAMPLE = """
import logging
from logging.handlers import RotatingFileHandler
from agent import ContentCreationAgent

def setup_logging():
    '''Configure comprehensive logging'''
    
    # Create logger
    logger = logging.getLogger('content_agent')
    logger.setLevel(logging.DEBUG)
    
    # File handler with rotation
    handler = RotatingFileHandler(
        'content_agent.log',
        maxBytes=10485760,  # 10MB
        backupCount=5
    )
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    
    logger.addHandler(handler)
    return logger

# Usage with error recovery
logger = setup_logging()

def generate_content_with_retry(topic, max_retries=3):
    '''Generate content with automatic retry on failure'''
    agent = ContentCreationAgent()
    
    for attempt in range(max_retries):
        try:
            logger.info(f"Attempt {attempt + 1} to generate content for: {topic}")
            result = agent.generate_content(video_topic=topic)
            logger.info(f"Successfully generated content for: {topic}")
            return result
        except Exception as e:
            logger.warning(f"Attempt {attempt + 1} failed: {e}")
            if attempt == max_retries - 1:
                logger.error(f"Failed to generate content after {max_retries} attempts")
                raise
    
    return None
"""


# ============================================
# 9. PERFORMANCE OPTIMIZATION
# ============================================

PERFORMANCE_EXAMPLE = """
import time
from functools import wraps
from agent import ContentCreationAgent

def measure_performance(func):
    '''Decorator to measure function performance'''
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        
        print(f"{func.__name__} took {end_time - start_time:.2f} seconds")
        return result
    
    return wrapper

class CachedContentAgent(ContentCreationAgent):
    '''Content agent with caching'''
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cache = {}
    
    @measure_performance
    def generate_content(self, video_topic, *args, **kwargs):
        '''Generate content with caching'''
        
        # Check cache
        if video_topic in self.cache:
            print(f"Returning cached content for: {video_topic}")
            return self.cache[video_topic]
        
        # Generate new content
        result = super().generate_content(video_topic, *args, **kwargs)
        
        # Store in cache
        self.cache[video_topic] = result
        
        return result
    
    def clear_cache(self):
        '''Clear the cache'''
        self.cache.clear()

# Usage
agent = CachedContentAgent()
result1 = agent.generate_content("Python Tutorial")  # ~30 seconds
result2 = agent.generate_content("Python Tutorial")  # ~0.01 seconds (cached)
"""


# ============================================
# 10. TESTING AND QUALITY ASSURANCE
# ============================================

TESTING_EXAMPLE = """
import unittest
from agent import ContentCreationAgent, ScriptTone, ThumbnailStyle

class TestContentCreationAgent(unittest.TestCase):
    '''Unit tests for Content Creation Agent'''
    
    def setUp(self):
        '''Set up test fixtures'''
        self.agent = ContentCreationAgent()
    
    def test_agent_initialization(self):
        '''Test agent initialization'''
        self.assertIsNotNone(self.agent)
        self.assertEqual(self.agent.script_tone, ScriptTone.CASUAL)
    
    def test_custom_initialization(self):
        '''Test agent with custom settings'''
        agent = ContentCreationAgent(
            script_tone=ScriptTone.FUNNY,
            thumbnail_style=ThumbnailStyle.CARTOONISH
        )
        self.assertEqual(agent.script_tone, ScriptTone.FUNNY)
    
    def test_invalid_tone(self):
        '''Test error handling for invalid tone'''
        with self.assertRaises(ValueError):
            self.agent.generate_content(
                video_topic="Test Topic",
                style_tone="invalid_tone"
            )
    
    def test_empty_topic(self):
        '''Test error handling for empty topic'''
        with self.assertRaises(ValueError):
            self.agent.generate_content(video_topic="")

if __name__ == '__main__':
    unittest.main()
"""


# ============================================
# SUMMARY
# ============================================

SUMMARY = """
Integration Summary:

1. Web Frameworks:
   - Flask: REST API endpoints
   - FastAPI: Modern async API
   - Django: Full framework integration

2. Task Queues:
   - Celery: Distributed task processing
   - APScheduler: Scheduled tasks

3. Databases:
   - SQLite: Local storage
   - Consider: PostgreSQL, MongoDB for larger scale

4. Custom Extensions:
   - Extend ContentCreationAgent class
   - Add domain-specific features
   - Override methods as needed

5. Error Handling:
   - Implement retry logic
   - Proper logging
   - Graceful degradation

6. Performance:
   - Implement caching
   - Measure performance
   - Optimize API calls

7. Testing:
   - Unit tests for components
   - Integration tests for workflows
   - Mock external APIs

8. Deployment:
   - Docker containerization
   - Environment configuration
   - Monitoring and logging

For more details, see README.md and code examples above.
"""

# Print all examples
if __name__ == "__main__":
    print("Content Creation Agent - Integration Guide")
    print("=" * 70)
    print("\nThis file contains integration examples for:")
    print("- Flask Web App")
    print("- FastAPI")
    print("- Celery Task Queue")
    print("- Django Framework")
    print("- Database Integration")
    print("- APScheduler")
    print("- Custom Extensions")
    print("- Logging and Error Recovery")
    print("- Performance Optimization")
    print("- Testing and QA")
    print("\nSee the code examples above for implementation details.")
