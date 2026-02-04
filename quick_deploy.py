#!/usr/bin/env python3
"""
Quick Live Link Options for PhishIt
Multiple ways to get your site online FAST
"""

import subprocess
import webbrowser
import time

def create_render_files():
    """Create Render.com deployment files"""
    render_yaml = """
services:
  # Web Service
  - type: web
    name: phishit-detector
    env: python
    plan: free
    buildCommand: "pip install -r requirements.txt"
    startCommand: "gunicorn --bind 0.0.0.0:$PORT --workers 3 app:app"
    envVars:
      - key: FLASK_ENV
        value: production
      - key: PYTHONPATH
        value: .
    
  # PostgreSQL Database (if needed)
  - type: pserv
    name: postgres
    plan: free
    env: docker
    dockerfilePath: ./postgres.Dockerfile
    
  # Redis (if needed)
  - type: pserv
    name: redis
    plan: free
    env: docker
    dockerfilePath: ./redis.Dockerfile
"""
    
    with open('render.yaml', 'w') as f:
        f.write(render_yaml)
    print("Render.com files created")

def create_pythonanywhere_files():
    """Create PythonAnywhere deployment files"""
    pa_script = """
# PythonAnywhere deployment script
# Upload your files to PythonAnywhere and run this

import os
import sys

# Install requirements
os.system("pip install -r requirements.txt")

# Set environment variables
os.environ['FLASK_ENV'] = 'production'
os.environ['PYTHONPATH'] = '/home/yourusername/mysite'

# Start the app
os.system("gunicorn --bind 0.0.0.0:8000 --workers 2 app:app")
"""
    
    with open('pythonanywhere_deploy.py', 'w') as f:
        f.write(pa_script)
    print("PythonAnywhere files created")

def create_vercel_files():
    """Create Vercel deployment files"""
    vercel_config = """
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ],
  "env": {
    "FLASK_ENV": "production"
  }
}
"""
    
    with open('vercel.json', 'w') as f:
        f.write(vercel_config)
    print("Vercel files created")

def create_github_pages():
    """Create GitHub Pages static version"""
    static_script = """
# Convert to static site for GitHub Pages
# This creates a simplified version that works on GitHub Pages

import os
import shutil

def create_static_site():
    # Create static directory
    if os.path.exists('static_site'):
        shutil.rmtree('static_site')
    os.makedirs('static_site')
    
    # Copy static files
    if os.path.exists('static'):
        shutil.copytree('static', 'static_site/static')
    
    # Create index.html (simplified version)
    index_html = """
<!DOCTYPE html>
<html>
<head>
    <title>PhishIt - Phishing Detection</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; background: #1a1a2e; color: white; }
        .container { max-width: 800px; margin: 50px auto; padding: 20px; }
        .header { text-align: center; margin-bottom: 40px; }
        .demo { background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px; margin: 20px 0; }
        .btn { background: #6366f1; color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; }
        .btn:hover { background: #5558e3; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>PhishIt - Phishing Detection System</h1>
            <p>Advanced phishing detection using machine learning</p>
        </div>
        
        <div class="demo">
            <h2>Demo Version</h2>
            <p>This is a static demo of PhishIt. For full functionality, please deploy the full version.</p>
            <p>Features include:</p>
            <ul>
                <li>URL Analysis</li>
                <li>QR Code Scanning</li>
                <li>Image OCR Detection</li>
                <li>Machine Learning Classification</li>
            </ul>
            <button class="btn" onclick="alert('This is a demo. Deploy full version for live functionality!')">
                Try Demo
            </button>
        </div>
        
        <div class="demo">
            <h2>Get Full Version</h2>
            <p>To get the full working version with live detection:</p>
            <ol>
                <li>Deploy to Heroku (free)</li>
                <li>Deploy to Render.com (free)</li>
                <li>Deploy to PythonAnywhere (free tier)</li>
                <li>Deploy to VPS (full control)</li>
            </ol>
        </div>
    </div>
</body>
</html>
"""
    
    with open('static_site/index.html', 'w') as f:
        f.write(index_html)
    
    print("Static site created in 'static_site' directory")

def show_live_options():
    """Show all live deployment options"""
    print("🌐 LIVE LINK OPTIONS FOR PHISHIT")
    print("=" * 50)
    
    print("\n1. HEROKU (Recommended - Free)")
    print("   Link: https://phishit-detector.herokuapp.com")
    print("   Steps:")
    print("   - Install Heroku CLI")
    print("   - Run: deploy_heroku.bat")
    print("   - Get live link instantly")
    
    print("\n2. RENDER.COM (Free)")
    print("   Link: https://phishit-detector.onrender.com")
    print("   Steps:")
    print("   - Sign up at render.com")
    print("   - Connect GitHub repo")
    print("   - Auto-deploy and get link")
    
    print("\n3. PYTHONANYWHERE (Free Tier)")
    print("   Link: https://yourusername.pythonanywhere.com")
    print("   Steps:")
    print("   - Sign up at pythonanywhere.com")
    print("   - Upload files")
    print("   - Run web app")
    
    print("\n4. VERCEL (Free)")
    print("   Link: https://phishit-detector.vercel.app")
    print("   Steps:")
    print("   - Install Vercel CLI")
    print("   - Run: vercel")
    print("   - Get instant live link")
    
    print("\n5. GITHUB PAGES (Free)")
    print("   Link: https://yourusername.github.io/phishit")
    print("   Steps:")
    print("   - Create static version")
    print("   - Push to GitHub")
    print("   - Enable GitHub Pages")
    
    print("\n6. VPS (Paid - Full Control)")
    print("   Link: Your custom domain")
    print("   Steps:")
    print("   - Rent VPS ($5-10/month)")
    print("   - Deploy with Docker")
    print("   - Get custom domain")

def create_quick_guide():
    """Create quick deployment guide"""
    guide = """
# QUICK LIVE LINK GUIDE

## FASTEST OPTION: Heroku (5 minutes)

1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli
2. Run: deploy_heroku.bat
3. Get link: https://phishit-detector.herokuapp.com

## ALTERNATIVE OPTIONS:

### Render.com (3 minutes)
1. Go to render.com
2. Connect GitHub
3. Deploy automatically
4. Link: https://phishit-detector.onrender.com

### PythonAnywhere (10 minutes)
1. Sign up at pythonanywhere.com
2. Upload your files
3. Install requirements
4. Start web app
5. Link: https://yourusername.pythonanywhere.com

### Vercel (2 minutes)
1. Install Vercel CLI
2. Run: vercel
3. Link: https://phishit-detector.vercel.app

## RECOMMENDED:
Use Heroku for fastest setup and free tier!
"""
    
    with open('QUICK_LIVE_GUIDE.md', 'w') as f:
        f.write(guide)
    print("Quick guide created: QUICK_LIVE_GUIDE.md")

def main():
    """Main function to show all options"""
    create_render_files()
    create_pythonanywhere_files()
    create_vercel_files()
    create_github_pages()
    show_live_options()
    create_quick_guide()
    
    print("\n" + "=" * 50)
    print("🚀 FASTEST WAY TO GET LIVE LINK:")
    print("=" * 50)
    print("1. Install Heroku CLI")
    print("2. Run: deploy_heroku.bat")
    print("3. Get live link: https://phishit-detector.herokuapp.com")
    print("\n⏱️  Time: 5 minutes")
    print("💰 Cost: Free")
    print("🔧 Setup: Easiest")

if __name__ == "__main__":
    main()
