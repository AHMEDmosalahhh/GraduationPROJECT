@echo off
echo Deploying PhishIt to Heroku...

REM Check if Heroku CLI is installed
heroku --version >nul 2>&1
if errorlevel 1 (
    echo Installing Heroku CLI...
    echo Please visit: https://devcenter.heroku.com/articles/heroku-cli
    echo After installation, run this script again.
    pause
    exit /b 1
)

REM Login to Heroku
echo Logging into Heroku...
heroku login

REM Create Heroku app
echo Creating Heroku app...
heroku create phishit-detector

REM Deploy to Heroku
echo Deploying to Heroku...
git add .
git commit -m "Deploy PhishIt"
git push heroku main

echo Opening your live site...
heroku open

echo Your PhishIt site is now live!
echo Check: https://phishit-detector.herokuapp.com
pause
