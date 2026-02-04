from flask import Flask, request, Response, render_template, redirect, url_for, flash, session
import pickle
import os
import re
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

# Optional imports for QR code and image processing
try:
    import cv2
    import numpy as np
    QR_AVAILABLE = True
except ImportError:
    QR_AVAILABLE = False
    print("Warning: opencv-python not installed. QR code scanning will be disabled.")

try:
    from pyzbar import pyzbar
    PYZBAR_AVAILABLE = True
except ImportError:
    PYZBAR_AVAILABLE = False
    print("Warning: pyzbar not installed. QR code scanning will be disabled.")

try:
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    PYTESSERACT_AVAILABLE = True
except ImportError:
    PYTESSERACT_AVAILABLE = False
    print("Warning: pytesseract not installed. OCR will be disabled.")

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("Warning: Pillow not installed. Image processing will be disabled.")

import io

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Create uploads directory if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# read our pickle file and label our logisticmodel as model
phish_model_ls = pickle.load(open('phishiing.pkl', 'rb'))

urlError = "Please enter url field or upload a file"


# User model for authentication
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def extract_urls_from_text(text):
    """Extract URLs from text using regex - improved pattern"""
    if not text:
        return []
    
    # More comprehensive URL patterns
    url_patterns = [
        # Standard URLs with http/https
        r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+',
        # URLs without protocol (www.example.com)
        r'(?:www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?',
        # Domain names
        r'[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?'
    ]
    
    urls = []
    for pattern in url_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            # Clean up the URL
            url = match.strip()
            # Add protocol if missing
            if not url.startswith(('http://', 'https://')):
                if '.' in url and not url.startswith('www.'):
                    url = 'https://' + url
                elif url.startswith('www.'):
                    url = 'https://' + url
            
            # Validate URL format
            if re.match(r'^https?://', url):
                urls.append(url)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_urls = []
    for url in urls:
        if url not in seen:
            seen.add(url)
            unique_urls.append(url)
    
    print(f"DEBUG: Extracted URLs from text: {unique_urls}")
    return unique_urls


def scan_qr_code(image_path):
    """Scan QR code from image and extract URL"""
    if not QR_AVAILABLE or not PYZBAR_AVAILABLE:
        return None
    try:
        image = cv2.imread(image_path)
        if image is None:
            print(f"DEBUG: Could not read image: {image_path}")
            return None
        
        print(f"DEBUG: Image loaded successfully, shape: {image.shape}")
        
        # Decode QR codes
        qr_codes = pyzbar.decode(image)
        print(f"DEBUG: Found {len(qr_codes)} QR codes")
        
        if qr_codes:
            for i, qr in enumerate(qr_codes):
                qr_data = qr.data.decode('utf-8')
                print(f"DEBUG: QR Code {i+1} raw data: '{qr_data}'")
                
                # Clean up the QR data
                cleaned_data = qr_data.strip()
                
                # Try to extract URLs from the QR data
                urls_from_qr = extract_urls_from_text(cleaned_data)
                if urls_from_qr:
                    print(f"DEBUG: URLs extracted from QR: {urls_from_qr}")
                    return urls_from_qr[0]  # Return first URL found
                
                # If no URLs found but data looks like a domain, add https://
                if '.' in cleaned_data and len(cleaned_data) > 3:
                    if not cleaned_data.startswith(('http://', 'https://')):
                        cleaned_data = 'https://' + cleaned_data
                    print(f"DEBUG: Treated as URL: {cleaned_data}")
                    return cleaned_data
                
                print(f"DEBUG: QR data doesn't look like a URL: '{cleaned_data}'")
                return cleaned_data  # Return raw data anyway
        else:
            print("DEBUG: No QR codes found in image")
        return None
    except Exception as e:
        print(f"DEBUG: QR code scanning error: {e}")
        return None


def extract_text_from_image(image_path):
    """Extract text from image using OCR"""
    if not PIL_AVAILABLE or not PYTESSERACT_AVAILABLE:
        print("DEBUG: OCR not available - PIL or Tesseract missing")
        return None
    try:
        image = Image.open(image_path)
        print(f"DEBUG: Image opened for OCR: {image_path}, size: {image.size}")
        
        # Use pytesseract to extract text
        text = pytesseract.image_to_string(image)
        print(f"DEBUG: Raw OCR text: '{text}'")
        
        # Clean up the text
        cleaned_text = text.strip()
        print(f"DEBUG: Cleaned OCR text: '{cleaned_text}'")
        
        if cleaned_text:
            return cleaned_text
        else:
            print("DEBUG: No text extracted from image")
            return None
            
    except Exception as e:
        print(f"DEBUG: OCR error: {e}")
        return None


def predict_url(url):
    """Predict if a URL is phishing using the ML model"""
    if not url or not url.strip():
        return None
    
    X_predict = [str(url)]
    try:
        y_Predict = ''.join(phish_model_ls.predict(X_predict))
        return y_Predict
    except Exception as e:
        print(f"Prediction error: {e}")
        return None


def get_result_image(prediction):
    """Get result image based on prediction"""
    if prediction == 'bad':
        return "<img src='../static/images/2.webp' alt='Phishing detected' class='max-h-48 w-auto object-contain mx-auto block''>"
    else:
        return "<img src='../static/images/123.gif' alt='Safe' class='max-h-48 w-auto object-contain mx-auto block''>"


@app.route('/')
def home():
    return render_template('index.php')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Please enter both username and password', 'error')
            return render_template('login.html')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash('Login successful!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('home'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if not username or not email or not password or not confirm_password:
            flash('Please fill in all fields', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
            return render_template('register.html')
        
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        
        try:
            db.session.add(new_user)
            db.session.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except:
            db.session.rollback()
            flash('Registration failed. Please try again.', 'error')
    
    return render_template('register.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('login'))

@app.route('/predict', methods=['POST'])
def predict():
    """Main prediction route - handles URL, QR code, and image inputs"""
    
    print("=== DEBUG: Predict function called ===")
    print("=== DEBUG: Request method:", request.method)
    print("=== DEBUG: Request files:", list(request.files.keys()))
    print("=== DEBUG: Request form:", list(request.form.keys()))
    
    # Check if URL was submitted
    url = request.form.get("EnterYourSite")
    print(f"DEBUG: URL input: '{url}'")
    
    # Check if file was uploaded
    uploaded_file = None

    # Debug: Print all form data
    print(f"DEBUG: Form data: {dict(request.form)}")
    print(f"DEBUG: Files: {dict(request.files)}")

    # Check QR upload
    if 'qr-file' in request.files:
        file = request.files['qr-file']
        print(f"DEBUG: QR file found: {file.filename}")
        if file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            print(f"DEBUG: Saving QR file to: {filepath}")
            file.save(filepath)
            print(f"DEBUG: QR file saved successfully")
            uploaded_file = filepath
        else:
            print(f"DEBUG: QR file invalid - filename: '{file.filename}', allowed: {allowed_file(file.filename) if file.filename else False}")
    else:
        print("DEBUG: No QR file in request")
            
    # Check Image upload
    if 'image-file' in request.files:
        file = request.files['image-file']
        print(f"DEBUG: Image file found: {file.filename}")
        if file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            print(f"DEBUG: Saving image file to: {filepath}")
            file.save(filepath)
            print(f"DEBUG: Image file saved successfully")
            uploaded_file = filepath
        else:
            print(f"DEBUG: Image file invalid - filename: '{file.filename}', allowed: {allowed_file(file.filename) if file.filename else False}")
    else:
        print("DEBUG: No image file in request")
    
    detected_urls = []
    detection_method = ""
    
    # Process URL input
    if url and url.strip():
        detected_urls.append(url.strip())
        detection_method = "Direct URL input"
        print(f"DEBUG: Added URL: {url.strip()}")
    
    # Process uploaded file (QR code or image)
    if uploaded_file:
        print(f"DEBUG: Processing uploaded file: {uploaded_file}")
        # First try to scan QR code
        qr_data = scan_qr_code(uploaded_file)
        print(f"DEBUG: QR scan result: {qr_data}")
        if qr_data:
            # Check if QR data is a URL or can be converted to one
            if isinstance(qr_data, list) and qr_data:
                # QR scan returned a list of URLs
                detected_urls.extend(qr_data)
                detection_method = "QR Code scan"
                print(f"DEBUG: Added QR URLs: {qr_data}")
            elif isinstance(qr_data, str):
                # QR scan returned a string, check if it's a URL
                urls_from_qr = extract_urls_from_text(qr_data)
                if urls_from_qr:
                    detected_urls.extend(urls_from_qr)
                    detection_method = "QR Code scan"
                    print(f"DEBUG: Added extracted QR URLs: {urls_from_qr}")
                else:
                    # Treat the QR data as a potential URL
                    if '.' in qr_data and len(qr_data) > 3:
                        detected_urls.append(qr_data)
                        detection_method = "QR Code scan"
                        print(f"DEBUG: Added QR data as URL: {qr_data}")
                    else:
                        print(f"DEBUG: QR data doesn't look like a URL: {qr_data}")
        else:
            # If no QR code, try OCR to extract text/URLs
            text = extract_text_from_image(uploaded_file)
            print(f"DEBUG: OCR result: '{text}'")
            if text:
                urls_from_text = extract_urls_from_text(text)
                print(f"DEBUG: URLs from text: {urls_from_text}")
                if urls_from_text:
                    detected_urls.extend(urls_from_text)
                    detection_method = "Image OCR"
                    print(f"DEBUG: Added OCR URLs: {urls_from_text}")
                else:
                    # If no URLs found but text contains domains, try to convert
                    words = text.split()
                    for word in words:
                        if '.' in word and len(word) > 3:
                            if not word.startswith(('http://', 'https://')):
                                word = 'https://' + word
                            detected_urls.append(word)
                            detection_method = "Image OCR (domain detection)"
                            print(f"DEBUG: Added word as URL: {word}")
                            break  # Only add first potential domain
            else:
                print("DEBUG: No text extracted from image")
        
        # Clean up uploaded file
        try:
            os.remove(uploaded_file)
            print(f"DEBUG: Cleaned up file: {uploaded_file}")
        except:
            print(f"DEBUG: Failed to clean up file: {uploaded_file}")
    
    print(f"DEBUG: Final detected URLs: {detected_urls}")
    print(f"DEBUG: Detection method: {detection_method}")
    
    # If no URLs detected
    if not detected_urls:
        error_msg = "No URL detected. Please enter a URL"
        if not QR_AVAILABLE or not PYZBAR_AVAILABLE:
            error_msg += " (QR code scanning unavailable - install opencv-python and pyzbar)"
        if not PYTESSERACT_AVAILABLE or not PIL_AVAILABLE:
            error_msg += " (Image OCR unavailable - install pytesseract and Pillow)"
        error_msg += "."
        print(f"DEBUG: Returning error: {error_msg}")
        return render_template('index.php', 
                           results=None,
                           detection_method=detection_method,
                           error_message=error_msg)
    
    # Predict for each detected URL
    results = []
    for url in detected_urls:
        prediction = predict_url(url)
        print(f"DEBUG: Prediction for {url}: {prediction}")
        if prediction:
            result_img = get_result_image(prediction)
            status = "PHISHING DETECTED" if prediction == 'bad' else "SAFE"
            results.append({
                'url': url,
                'status': status,
                'image': result_img,
                'prediction': prediction
            })
    
    print(f"DEBUG: Final results: {results}")
    print("=== DEBUG: End of predict function ===")

    if results:
     return render_template('index.php', 
                           results=results,
                           detection_method=detection_method,
                           error_message=None)
    else:
        error_msg = "Could not process the URL. Please try again."
        return render_template('index.php', 
                           results=None,
                           detection_method=detection_method,
                           error_message=error_msg)

@app.route('/predict_url', methods=['POST'])
def predict_url_route():
    """Legacy route for URL-only prediction (backward compatibility)"""
    return predict()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
