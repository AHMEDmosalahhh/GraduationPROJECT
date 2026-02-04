#!/usr/bin/env python3
"""
PhishIt Live Deployment Setup
Configures the website for live hosting
"""

import os
import sys
from flask import Flask
from flask_login import LoginManager
from werkzeug.security import generate_password_hash

def create_production_config():
    """Create production configuration"""
    config = """
# Production Configuration for PhishIt
import os

class ProductionConfig:
    # Basic Flask Config
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-very-secure-secret-key-change-this-in-production'
    DEBUG = False
    TESTING = False
    
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///phishit.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload Configuration
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Security Settings
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    REMEMBER_COOKIE_SECURE = True
    REMEMBER_COOKIE_HTTPONLY = True
    
    # Email Configuration (for contact forms)
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in ['true', 'on', '1']
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # Analytics and Monitoring
    SENTRY_DSN = os.environ.get('SENTRY_DSN')
    GOOGLE_ANALYTICS_ID = os.environ.get('GOOGLE_ANALYTICS_ID')
    
    # Rate Limiting
    RATELIMIT_STORAGE_URL = os.environ.get('REDIS_URL', 'memory://')
    
    # Domain Configuration
    SERVER_NAME = os.environ.get('SERVER_NAME')  # e.g., 'yourdomain.com'
    PREFERRED_URL_SCHEME = 'https'
"""
    
    with open('config.py', 'w') as f:
        f.write(config)
    print("✅ Production config created")

def create_requirements_file():
    """Create requirements.txt for production"""
    requirements = """
# Core Flask Dependencies
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
Flask-Login==0.6.3
Flask-WTF==1.1.1
Flask-Mail==0.9.1
Werkzeug==2.3.7

# Machine Learning
scikit-learn==1.3.0
pandas==2.0.3
numpy==1.24.3

# Image Processing
Pillow==10.0.0
opencv-python==4.8.0.76
pytesseract==0.3.10
pyzbar==0.1.9

# Security and Utilities
bcrypt==4.0.1
python-dotenv==1.0.0
gunicorn==21.2.0

# Production Server
psycopg2-binary==2.9.7  # For PostgreSQL
redis==4.6.0  # For session storage and caching

# Monitoring and Logging
sentry-sdk[flask]==1.28.1

# Development Tools (remove in production)
pytest==7.4.0
pytest-flask==1.2.0
"""
    
    with open('requirements.txt', 'w') as f:
        f.write(requirements)
    print("✅ Requirements file created")

def create_docker_files():
    """Create Docker configuration for deployment"""
    
    # Dockerfile
    dockerfile = """
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    tesseract-ocr \\
    tesseract-ocr-eng \\
    libgl1-mesa-glx \\
    libglib2.0-0 \\
    libsm6 \\
    libxext6 \\
    libxrender-dev \\
    libgomp1 \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create uploads directory
RUN mkdir -p uploads

# Set environment variables
ENV FLASK_APP=app.py
ENV FLASK_ENV=production
ENV PYTHONPATH=/app

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:5000/ || exit 1

# Run the application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "app:app"]
"""
    
    with open('Dockerfile', 'w') as f:
        f.write(dockerfile)
    
    # docker-compose.yml
    docker_compose = """
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - SECRET_KEY=${SECRET_KEY}
      - DATABASE_URL=${DATABASE_URL}
      - MAIL_SERVER=${MAIL_SERVER}
      - MAIL_PORT=${MAIL_PORT}
      - MAIL_USERNAME=${MAIL_USERNAME}
      - MAIL_PASSWORD=${MAIL_PASSWORD}
    volumes:
      - ./uploads:/app/uploads
    depends_on:
      - db
      - redis
    restart: unless-stopped

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=phishit
      - POSTGRES_USER=phishit
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:
"""
    
    with open('docker-compose.yml', 'w') as f:
        f.write(docker_compose)
    
    # .env template
    env_template = """
# Environment Variables for PhishIt
# Copy this to .env and fill in your values

# Flask Configuration
SECRET_KEY=your-very-secure-secret-key-change-this
FLASK_ENV=production
SERVER_NAME=yourdomain.com

# Database Configuration
DATABASE_URL=postgresql://phishit:your-db-password@db:5432/phishit
DB_PASSWORD=your-secure-db-password

# Email Configuration
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Redis Configuration
REDIS_URL=redis://redis:6379/0

# Monitoring
SENTRY_DSN=your-sentry-dsn
GOOGLE_ANALYTICS_ID=your-ga-id
"""
    
    with open('.env.example', 'w') as f:
        f.write(env_template)
    
    print("✅ Docker files created")

def create_nginx_config():
    """Create Nginx configuration"""
    nginx_config = """
events {
    worker_connections 1024;
}

http {
    upstream app {
        server web:5000;
    }

    server {
        listen 80;
        server_name yourdomain.com www.yourdomain.com;
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name yourdomain.com www.yourdomain.com;

        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers HIGH:!aNULL:!MD5;

        client_max_body_size 20M;

        location / {
            proxy_pass http://app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_read_timeout 300;
            proxy_connect_timeout 300;
            proxy_send_timeout 300;
        }

        location /static/ {
            alias /app/static/;
            expires 1y;
            add_header Cache-Control "public, immutable";
        }

        location /uploads/ {
            alias /app/uploads/;
            expires 1d;
            add_header Cache-Control "public";
        }
    }
}
"""
    
    with open('nginx.conf', 'w') as f:
        f.write(nginx_config)
    print("✅ Nginx configuration created")

def create_startup_script():
    """Create startup script for deployment"""
    startup_script = """
#!/bin/bash

# PhishIt Deployment Script
echo "🚀 Starting PhishIt Deployment..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "📋 Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your configuration"
    exit 1
fi

# Build and start services
echo "🔨 Building Docker containers..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

echo "⏳ Waiting for services to start..."
sleep 10

echo "🔧 Running database migrations..."
docker-compose exec web python -c "
from app import app, db
with app.app_context():
    db.create_all()
    print('Database tables created')
"

echo "✅ PhishIt is now live!"
echo "🌐 Access your site at: https://yourdomain.com"
echo "📊 Check logs with: docker-compose logs -f"
"""
    
    with file('deploy.sh', 'w') as f:
        f.write(startup_script)
    
    # Make script executable
    os.chmod('deploy.sh', 0o755)
    print("✅ Startup script created")

def create_heroku_files():
    """Create Heroku deployment files"""
    
    # Procfile
    procfile = """
web: gunicorn --bind 0.0.0.0:$PORT --workers 4 --timeout 120 app:app
"""
    
    with open('Procfile', 'w') as f:
        f.write(procfile)
    
    # runtime.txt
    runtime = """
python-3.10.12
"""
    
    with open('runtime.txt', 'w') as f:
        f.write(runtime)
    
    # app.json
    app_json = """
{
  "name": "PhishIt",
  "description": "Advanced phishing detection system",
  "keywords": ["phishing", "security", "detection", "ml"],
  "website": "https://github.com/yourusername/phishit",
  "repository": "https://github.com/yourusername/phishit",
  "logo": "https://yourdomain.com/logo.png",
  "success_url": "/",
  "env": {
    "FLASK_ENV": "production",
    "PYTHONPATH": "."
  },
  "buildpacks": [
    {
      "url": "heroku/python"
    }
  ]
}
"""
    
    with open('app.json', 'w') as f:
        f.write(app_json)
    
    print("✅ Heroku files created")

def main():
    """Main deployment setup function"""
    print("🚀 Setting up PhishIt for Live Deployment")
    print("=" * 50)
    
    create_production_config()
    create_requirements_file()
    create_docker_files()
    create_nginx_config()
    create_startup_script()
    create_heroku_files()
    
    print("\n✅ Live Deployment Setup Complete!")
    print("=" * 50)
    print("📁 Files Created:")
    print("  - config.py (production configuration)")
    print("  - requirements.txt (production dependencies)")
    print("  - Dockerfile (container configuration)")
    print("  - docker-compose.yml (multi-service setup)")
    print("  - nginx.conf (web server configuration)")
    print("  - deploy.sh (deployment script)")
    print("  - .env.example (environment template)")
    print("  - Procfile (Heroku process)")
    print("  - runtime.txt (Python version)")
    print("  - app.json (Heroku configuration)")
    
    print("\n🎯 Deployment Options:")
    print("1. Docker Deployment:")
    print("   - Edit .env file")
    print("   - Run: ./deploy.sh")
    print("")
    print("2. Heroku Deployment:")
    print("   - Install Heroku CLI")
    print("   - Run: heroku create")
    print("   - Run: git push heroku main")
    print("")
    print("3. VPS Deployment:")
    print("   - Copy files to server")
    print("   - Install dependencies")
    print("   - Run: gunicorn app:app")
    
    print("\n🔧 Next Steps:")
    print("1. Choose your deployment method")
    print("2. Configure environment variables")
    print("3. Set up domain and SSL")
    print("4. Deploy your PhishIt website!")

if __name__ == "__main__":
    main()
