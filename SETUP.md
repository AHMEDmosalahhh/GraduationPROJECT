# Phishing Detection App - Setup Guide

## Installation

1. Install the required dependencies:
```bash
pip install Flask==3.0.0 scikit-learn nltk opencv-python pyzbar pytesseract Pillow numpy Flask-SQLAlchemy==3.1.1 Flask-Login==0.6.3 Werkzeug==3.0.1
```

2. Run the application:
```bash
python app.py
```

## Features Added

### 🔐 User Authentication System
- **Login Page**: Modern dark design with secure authentication
- **Registration Page**: User signup with validation
- **Database**: SQLite database with user management
- **Password Security**: Hashed passwords using Werkzeug

### 🎨 Dark Modern Design
- **Complete UI Overhaul**: Dark theme with glass morphism effects
- **Responsive Design**: Mobile-friendly interface
- **Modern Components**: Tailwind CSS with custom styling
- **Navigation**: User menu with login/logout functionality

### 🛡️ Security Features
- **Route Protection**: Main app requires authentication
- **Session Management**: Secure user sessions
- **Input Validation**: Form validation and sanitization
- **Flash Messages**: User feedback system

### 📱 Enhanced User Experience
- **Tabbed Interface**: URL, QR Code, and Image scanning
- **Real-time Feedback**: Detection results with visual indicators
- **Error Handling**: Comprehensive error messages
- **Mobile Support**: Responsive design for all devices

## Usage

1. **First Time**: Register a new account
2. **Login**: Access the phishing detection tool
3. **Scan URLs**: Enter URLs or upload QR codes/images
4. **View Results**: Get instant phishing detection results

## Database

The app automatically creates a SQLite database (`users.db`) on first run with:
- User accounts with encrypted passwords
- Session management
- User data persistence

## Security Notes

- Change the `SECRET_KEY` in production
- Use HTTPS in production
- Regular database backups recommended
- Monitor for suspicious activity
