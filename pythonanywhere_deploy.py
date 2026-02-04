#!/usr/bin/env python3
"""
PythonAnywhere Deployment - Instant Live Link
No GitHub needed - direct upload
"""

import os
import zipfile
import webbrowser

def create_deployment_package():
    """Create a zip file with all necessary files"""
    print("Creating deployment package...")
    
    # Files to include
    files_to_include = [
        'app.py',
        'requirements.txt',
        'Procfile',
        'templates/index.php',
        'templates/login.html',
        'templates/register.html',
        'templates/about.html',
        'templates/contact.html',
        'static/',
        'phishiing.pkl',
        'phishing.pkl'
    ]
    
    # Create zip file
    with zipfile.ZipFile('phishit_deploy.zip', 'w') as zipf:
        for file_path in files_to_include:
            if os.path.exists(file_path):
                if os.path.isdir(file_path):
                    for root, dirs, files in os.walk(file_path):
                        for file in files:
                            file_full_path = os.path.join(root, file)
                            zipf.write(file_full_path, file_full_path)
                else:
                    zipf.write(file_path, file_path)
                print(f"Added: {file_path}")
    
    print("Deployment package created: phishit_deploy.zip")

def create_pythonanywhere_instructions():
    """Create step-by-step instructions"""
    instructions = """
# PYTHONANYWHERE DEPLOYMENT - 10 MINUTES TO LIVE!

## STEP 1: Sign Up
1. Go to: https://www.pythonanywhere.com
2. Click "Sign up" → "Create a Beginner account"
3. Verify your email

## STEP 2: Create Web App
1. Click "Web" tab (left menu)
2. Click "Add a new web app"
3. Select "Flask" framework
4. Select "Python 3.10"
5. Click "Next"

## STEP 3: Configure
1. Project name: `phishit`
2. Python path: `/home/yourusername/phishit/app.py`
3. Click "Next"

## STEP 4: Upload Files
1. Go to "Files" tab
2. Upload "phishit_deploy.zip"
3. Right-click the zip file → "Unzip"
4. Move files to `/home/yourusername/phishit/`

## STEP 5: Install Dependencies
1. Go to "Consoles" tab → "Bash"
2. Run: `cd ~/phishit`
3. Run: `pip install -r requirements.txt`

## STEP 6: Configure Web App
1. Go back to "Web" tab
2. Click "Reload" button
3. Your site is now LIVE!

## YOUR LIVE LINK:
### https://yourusername.pythonanywhere.com

## TROUBLESHOOTING:
- If error: Check virtualenv path
- If blank: Reload web app
- If missing files: Re-upload zip file

## SUCCESS!
Your PhishIt website is live and working!
"""
    
    with open('PYTHONANYWHERE_DEPLOY.md', 'w') as f:
        f.write(instructions)
    print("Instructions created: PYTHONANYWHERE_DEPLOY.md")

def open_pythonanywhere():
    """Open PythonAnywhere signup"""
    try:
        import webbrowser
        webbrowser.open('https://www.pythonanywhere.com')
        print("Opening PythonAnywhere in your browser...")
    except:
        print("Please manually open: https://www.pythonanywhere.com")

def main():
    """Main deployment function"""
    print("PHISHIT - PYTHONANYWHERE DEPLOYMENT")
    print("=" * 50)
    
    # Create deployment package
    create_deployment_package()
    
    # Create instructions
    create_pythonanywhere_instructions()
    
    # Open signup page
    open_pythonanywhere()
    
    print("\n" + "=" * 50)
    print("READY FOR DEPLOYMENT!")
    print("=" * 50)
    print("1. PythonAnywhere is open in your browser")
    print("2. Follow PYTHONANYWHERE_DEPLOY.md instructions")
    print("3. Upload phishit_deploy.zip when prompted")
    print("4. Get live link in 10 minutes!")
    print("\nYour link will be:")
    print("https://yourusername.pythonanywhere.com")

if __name__ == "__main__":
    main()
