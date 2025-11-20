#!/usr/bin/env python3
"""
Deployment Guide for Content Creation Agent

This file provides instructions and scripts for deploying the
Content Creation Agent in various environments.

Author: AI Content Creator
Version: 1.0.0
"""

# ============================================
# DOCKER DEPLOYMENT
# ============================================

DOCKERFILE_CONTENT = """
# Use official Python runtime as base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port (if using with web framework)
EXPOSE 5000

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Run the application
CMD ["python", "agent.py"]
"""

DOCKER_COMPOSE_CONTENT = """
version: '3.8'

services:
  content-agent:
    build: .
    container_name: content-creation-agent
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - POLLINATIONS_API_URL=https://api.pollinations.ai/v1
      - USER_TIMEZONE=UTC
    volumes:
      - ./output:/app/output
    ports:
      - "5000:5000"
    restart: unless-stopped
"""

DOCKER_INSTRUCTIONS = """
Docker Deployment Instructions:

1. Create Dockerfile in project root (see DOCKERFILE_CONTENT above)

2. Build Docker image:
   docker build -t content-agent:latest .

3. Run container:
   docker run -e GEMINI_API_KEY=your_key_here content-agent:latest

4. Using Docker Compose:
   docker-compose up -d

5. View logs:
   docker logs content-agent

6. Stop container:
   docker stop content-agent
"""

# ============================================
# HEROKU DEPLOYMENT
# ============================================

PROCFILE_CONTENT = """
web: gunicorn app:app
worker: python agent.py
"""

HEROKU_INSTRUCTIONS = """
Heroku Deployment Instructions:

1. Install Heroku CLI:
   https://devcenter.heroku.com/articles/heroku-cli

2. Login to Heroku:
   heroku login

3. Create Heroku app:
   heroku create your-app-name

4. Set environment variables:
   heroku config:set GEMINI_API_KEY=your_key_here

5. Push to Heroku:
   git push heroku main

6. View logs:
   heroku logs --tail

7. Scale workers:
   heroku ps:scale worker=1
"""

# ============================================
# AWS DEPLOYMENT
# ============================================

AWS_LAMBDA_HANDLER = """
import json
import os
from agent import ContentCreationAgent

def lambda_handler(event, context):
    '''
    AWS Lambda handler for Content Creation Agent
    '''
    try:
        # Parse input
        body = json.loads(event.get('body', '{}'))
        topic = body.get('topic', 'Default Topic')
        
        # Initialize agent
        agent = ContentCreationAgent()
        
        # Generate content
        result = agent.generate_content(
            video_topic=topic,
            save_to_file=False
        )
        
        # Return response
        return {
            'statusCode': 200,
            'body': json.dumps(result)
        }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
"""

AWS_INSTRUCTIONS = """
AWS Deployment Instructions:

1. Using AWS Lambda:
   - Package code as ZIP file
   - Create Lambda function
   - Set environment variables
   - Upload handler code
   - Configure API Gateway endpoint

2. Using EC2:
   - Launch EC2 instance
   - Install Python 3.9+
   - Clone repository
   - Install dependencies
   - Run application
   - Configure security groups

3. Using ECS (Docker):
   - Create Docker image
   - Push to ECR (Elastic Container Registry)
   - Create ECS task definition
   - Launch container service
   - Configure load balancer

4. Using Beanstalk:
   - Prepare application
   - Create Beanstalk environment
   - Deploy application
   - Configure auto-scaling
"""

# ============================================
# GOOGLE CLOUD DEPLOYMENT
# ============================================

GCP_CLOUD_RUN_INSTRUCTIONS = """
Google Cloud Run Deployment:

1. Create app.py for Cloud Run:
   - Flask or FastAPI application
   - Listens on PORT environment variable
   - Implements health check endpoint

2. Create Dockerfile

3. Deploy to Cloud Run:
   gcloud run deploy content-agent \\
     --source . \\
     --platform managed \\
     --region us-central1 \\
     --allow-unauthenticated \\
     --set-env-vars GEMINI_API_KEY=your_key

4. Invoke function:
   curl https://your-url.cloudfunctions.net/generate-content
"""

GCP_CLOUD_FUNCTION = """
def generate_content_http(request):
    '''
    Google Cloud Function HTTP trigger
    '''
    import json
    from agent import ContentCreationAgent
    
    try:
        request_json = request.get_json()
        topic = request_json.get('topic', 'Default Topic')
        
        agent = ContentCreationAgent()
        result = agent.generate_content(video_topic=topic)
        
        return json.dumps(result), 200
    except Exception as e:
        return json.dumps({'error': str(e)}), 500
"""

# ============================================
# AZURE DEPLOYMENT
# ============================================

AZURE_INSTRUCTIONS = """
Azure Deployment Options:

1. Azure Container Instances:
   - Create Docker image
   - Push to Azure Container Registry
   - Deploy container instance

2. Azure App Service:
   - Deploy Python application
   - Configure environment variables
   - Enable continuous deployment

3. Azure Functions:
   - Create function app
   - Deploy HTTP-triggered function
   - Configure bindings

4. Azure Kubernetes Service (AKS):
   - Create Kubernetes cluster
   - Deploy container to AKS
   - Configure ingress

Commands:
  az container create --name content-agent \\
    --image myregistry.azurecr.io/content-agent \\
    --environment-variables GEMINI_API_KEY=key
"""

# ============================================
# SYSTEM ADMINISTRATION DEPLOYMENT
# ============================================

SYSTEMD_SERVICE = """
[Unit]
Description=Content Creation Agent
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/content-agent
ExecStart=/home/ubuntu/content-agent/venv/bin/python agent.py
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
"""

SYSTEMD_INSTRUCTIONS = """
Linux Systemd Service Installation:

1. Create service file:
   sudo nano /etc/systemd/system/content-agent.service
   (paste SYSTEMD_SERVICE content above)

2. Reload systemd:
   sudo systemctl daemon-reload

3. Enable service:
   sudo systemctl enable content-agent

4. Start service:
   sudo systemctl start content-agent

5. Check status:
   sudo systemctl status content-agent

6. View logs:
   sudo journalctl -u content-agent -f
"""

NGINX_CONFIG = """
upstream content_agent {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://content_agent;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
"""

# ============================================
# KUBERNETES DEPLOYMENT
# ============================================

KUBERNETES_DEPLOYMENT = """
apiVersion: apps/v1
kind: Deployment
metadata:
  name: content-agent
spec:
  replicas: 3
  selector:
    matchLabels:
      app: content-agent
  template:
    metadata:
      labels:
        app: content-agent
    spec:
      containers:
      - name: content-agent
        image: your-registry/content-agent:latest
        ports:
        - containerPort: 5000
        env:
        - name: GEMINI_API_KEY
          valueFrom:
            secretKeyRef:
              name: content-agent-secret
              key: gemini-key
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: content-agent-service
spec:
  selector:
    app: content-agent
  ports:
  - protocol: TCP
    port: 80
    targetPort: 5000
  type: LoadBalancer
"""

KUBERNETES_INSTRUCTIONS = """
Kubernetes Deployment:

1. Create Docker image and push to registry

2. Create namespace:
   kubectl create namespace content-agent

3. Create secret for API key:
   kubectl create secret generic content-agent-secret \\
     --from-literal=gemini-key=your_key \\
     -n content-agent

4. Deploy application:
   kubectl apply -f deployment.yaml -n content-agent

5. Check deployment status:
   kubectl get deployment -n content-agent
   kubectl get pods -n content-agent

6. View logs:
   kubectl logs -f deployment/content-agent -n content-agent

7. Scale deployment:
   kubectl scale deployment content-agent --replicas=5

8. Update image:
   kubectl set image deployment/content-agent \\
     content-agent=myregistry/content-agent:v2 -n content-agent
"""

# ============================================
# GITHUB ACTIONS CI/CD
# ============================================

GITHUB_ACTIONS_WORKFLOW = """
name: Deploy Content Agent

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        python -m pytest tests/
    
    - name: Check code quality
      run: |
        pip install flake8
        flake8 . --count --select=E9,F63,F7,F82 --show-source

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Build and push Docker image
      uses: docker/build-push-action@v2
      with:
        context: .
        push: true
        tags: |
          myregistry/content-agent:latest
          myregistry/content-agent:${{ github.sha }}
        registry: myregistry
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
    
    - name: Deploy to production
      run: |
        echo "Deploying to production..."
        # Add your deployment commands here
"""

# ============================================
# CHECKLIST FOR DEPLOYMENT
# ============================================

DEPLOYMENT_CHECKLIST = """
Pre-Deployment Checklist:

Environment:
  ☐ Python 3.8+ installed
  ☐ Virtual environment created
  ☐ Dependencies installed
  ☐ .env file configured
  ☐ GEMINI_API_KEY set
  ☐ All tests passing

Code Quality:
  ☐ Code reviewed
  ☐ Docstrings complete
  ☐ Error handling verified
  ☐ Logging configured
  ☐ Comments added for complex logic

Security:
  ☐ API keys not in code
  ☐ Environment variables used
  ☐ Secrets manager configured
  ☐ Input validation in place
  ☐ Rate limiting considered

Performance:
  ☐ Response times acceptable
  ☐ Memory usage tested
  ☐ CPU usage monitored
  ☐ Caching implemented where needed
  ☐ Database connections pooled

Monitoring:
  ☐ Logging configured
  ☐ Error tracking setup
  ☐ Health checks implemented
  ☐ Alerts configured
  ☐ Performance metrics collected

Documentation:
  ☐ README updated
  ☐ API documentation complete
  ☐ Deployment guide written
  ☐ Troubleshooting guide created
  ☐ Team trained

Deployment:
  ☐ Backup created
  ☐ Rollback plan ready
  ☐ Deployment window scheduled
  ☐ Team on standby
  ☐ Post-deployment tests planned
"""

# ============================================
# PRODUCTION CHECKLIST
# ============================================

PRODUCTION_CHECKLIST = """
Post-Deployment Checklist:

Immediate (0-1 hour):
  ☐ Application is running
  ☐ Health checks passing
  ☐ Basic functionality working
  ☐ No critical errors in logs
  ☐ Monitoring dashboard showing data

Short-term (1-24 hours):
  ☐ Performance metrics normal
  ☐ Error rate acceptable
  ☐ API responses fast enough
  ☐ Database connections stable
  ☐ No unusual traffic patterns

Long-term (1+ weeks):
  ☐ Uptime meets SLA
  ☐ Error rates stable
  ☐ Performance consistent
  ☐ User reports positive feedback
  ☐ Resource usage optimized

Ongoing:
  ☐ Daily monitoring
  ☐ Weekly performance review
  ☐ Monthly optimization
  ☐ Security audits scheduled
  ☐ Backup verification
"""

# ============================================
# MAIN SUMMARY
# ============================================

DEPLOYMENT_SUMMARY = """
Deployment Guide Summary:

The Content Creation Agent can be deployed in multiple environments:

1. Docker:
   - Container-based deployment
   - Works on any Docker-compatible platform
   - Recommended for consistency

2. Cloud Platforms:
   - AWS (Lambda, EC2, ECS, Beanstalk)
   - Google Cloud (Cloud Run, Cloud Functions)
   - Azure (Container Instances, App Service, AKS)
   - Heroku (easiest for beginners)

3. Traditional Servers:
   - Linux/Unix with systemd
   - Nginx reverse proxy
   - Systemd service management

4. Kubernetes:
   - Container orchestration
   - Auto-scaling
   - High availability
   - Recommended for enterprise

5. CI/CD:
   - GitHub Actions
   - GitLab CI
   - Jenkins
   - Automated testing and deployment

Choose based on:
- Infrastructure expertise
- Scale requirements
- Budget constraints
- Maintenance preferences
- Team size and skills

See individual sections above for detailed instructions.
"""

if __name__ == "__main__":
    print("DEPLOYMENT GUIDE")
    print("=" * 70)
    print("\nAvailable Deployment Options:")
    print("1. Docker Container")
    print("2. Heroku")
    print("3. AWS Services")
    print("4. Google Cloud")
    print("5. Azure")
    print("6. Linux Systemd")
    print("7. Kubernetes")
    print("8. GitHub Actions CI/CD")
    print("\nSee individual sections for detailed instructions.")
