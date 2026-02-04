#!/usr/bin/env python3
"""
Quick Heroku Deployment for PhishIt
Gets your site live in minutes
"""

import subprocess
import os

def setup_heroku():
    """Setup and deploy to Heroku"""
    print("Setting up Heroku deployment...")
    
    # Create simplified Heroku files
    procfile = """web: gunicorn --bind 0.0.0.0:$PORT --workers 3 --timeout 120 app:app"""
    
    with open('Procfile', 'w') as f:
        f.write(procfile)
    
    runtime = """python-3.10.12"""
    
    with open('runtime.txt', 'w') as f:
        f.write(runtime)
    
    requirements = """
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
Flask-Login==0.6.3
Werkzeug==2.3.7
scikit-learn==1.3.0
pandas==2.0.3
numpy==1.24.3
Pillow==10.0.0
opencv-python==4.8.0.76
pytesseract==0.3.10
pyzbar==0.1.9
bcrypt==4.0.1
gunicorn==21.2.0
"""
    
    with open('requirements.txt', 'w') as f:
        f.write(requirements)
    
    print("Heroku files created!")

def create_deploy_script():
    """Create deployment script"""
    script = """
@echo off
echo Deploying PhishIt to Heroku...

REM Check if Heroku CLI is installed
heroku --version >nul 2>&1
if errorlevel 1 (
    echo Please install Heroku CLI first: https://devcenter.heroku.com/articles/heroku-cli
    pause
    exit /b 1
)

REM Login to Heroku
echo Please login to Heroku...
heroku login

REM Create Heroku app
echo Creating Heroku app...
heroku create phishit-detector

REM Set environment variables
echo Setting environment variables...
heroku config:set FLASK_ENV=production
heroku config:set PYTHONPATH=.

REM Deploy to Heroku
echo Deploying to Heroku...
git add .
git commit -m "Deploy PhishIt to Heroku"
git push heroku main

echo Opening your live site...
heroku open

echo Your PhishIt site is now live!
echo Check your Heroku dashboard for the URL.
"""
    
    with open('deploy_heroku.bat', 'w') as f:
        f.write(script)
    
    print("Deploy script created: deploy_heroku.bat")

def main():
    print("Quick Heroku Setup for PhishIt")
    print("=" * 40)
    
    setup_heroku()
    create_deploy_script()
    
    print("\nSetup Complete!")
    print("=" * 40)
    print("To get your live link:")
    print("1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
    print("2. Run: deploy_heroku.bat")
    print("3. Your site will be live at: https://phishit-detector.herokuapp.com")
    print("4. Or check Heroku dashboard for your custom URL")

if __name__ == "__main__":
    main()
