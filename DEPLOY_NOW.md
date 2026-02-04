# DEPLOY PHISHIT NOW - 3 MINUTES TO LIVE!

## STEP 1: Render.com is now open in your browser

## STEP 2: Follow these exact steps:

### On Render.com:
1. **Click "Sign Up"** (top right)
2. **Sign up with GitHub** (easiest option)
3. **Click "New +"** (top left)
4. **Select "Web Service"**
5. **Click "Connect GitHub"** and authorize
6. **Select your repository** (or create new one)
7. **Use these settings:**
   - Name: `phishit-detector`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn --bind 0.0.0.0:$PORT --workers 3 app:app`
8. **Click "Create Web Service"**
9. **Wait 2-3 minutes** for deployment
10. **Get your live link!**

## YOUR LIVE LINK WILL BE:
### https://phishit-detector.onrender.com

## ALTERNATIVE: PythonAnywhere (Backup option)
1. Go to: https://www.pythonanywhere.com
2. Sign up for free account
3. Create "Web" app
4. Upload your files
5. Install requirements
6. Start the app

## FILES NEEDED (Already created):
- requirements.txt
- render.yaml
- Procfile
- app.py

## EXPECTED RESULTS:
- Time: 3 minutes
- Cost: FREE
- Link: Instant
- Features: Full PhishIt functionality

## TROUBLESHOOTING:
If deployment fails:
1. Check requirements.txt has all dependencies
2. Make sure app.py is the main Flask file
3. Verify start command is correct
4. Check Render.com logs for errors

## SUCCESS!
Your PhishIt website will be live and accessible to anyone with the link!
