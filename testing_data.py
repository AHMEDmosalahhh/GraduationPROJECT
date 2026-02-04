#!/usr/bin/env python3
"""
Complete Testing Data Generator for PhishIt Detection System
Creates URLs, QR codes, and images for comprehensive testing
"""

import os
import sys
import subprocess
from PIL import Image, ImageDraw, ImageFont
import textwrap
import uuid

# Try to import qrcode, install if not available
try:
    import qrcode
    QRCODE_AVAILABLE = True
except ImportError:
    QRCODE_AVAILABLE = False
    print("⚠️  qrcode not installed. Installing...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "qrcode[pil]"])
    import qrcode
    QRCODE_AVAILABLE = True

class TestingDataGenerator:
    def __init__(self):
        self.base_dir = "testing_data"
        self.create_directories()
    
    def create_directories(self):
        """Create all necessary directories"""
        dirs = [
            self.base_dir,
            f"{self.base_dir}/qr_codes/safe",
            f"{self.base_dir}/qr_codes/phishing", 
            f"{self.base_dir}/qr_codes/suspicious",
            f"{self.base_dir}/images/safe",
            f"{self.base_dir}/images/phishing",
            f"{self.base_dir}/images/text",
            f"{self.base_dir}/mockups"
        ]
        
        for dir_path in dirs:
            os.makedirs(dir_path, exist_ok=True)
        print("Directory structure created")
    
    def generate_urls_file(self):
        """Generate URLs dataset file"""
        urls_data = """# PhishIt Testing Dataset - URLs
# Format: URL | Label (phishing/safe/suspicious) | Category | Description

## SAFE URLs (Legitimate Websites)
https://www.google.com | safe | search_engine | Google Search Engine
https://www.facebook.com | safe | social_media | Facebook Social Network
https://www.github.com | safe | development | GitHub Code Repository
https://www.stackoverflow.com | safe | development | Stack Overflow Q&A
https://www.wikipedia.org | safe | encyclopedia | Wikipedia Encyclopedia
https://www.youtube.com | safe | video_platform | YouTube Video Platform
https://www.amazon.com | safe | ecommerce | Amazon E-commerce
https://www.linkedin.com | safe | professional_network | LinkedIn Professional Network
https://www.twitter.com | safe | social_media | Twitter Social Network
https://www.instagram.com | safe | social_media | Instagram Photo Sharing
https://www.microsoft.com | safe | technology | Microsoft Technology
https://www.apple.com | safe | technology | Apple Technology
https://www.netflix.com | safe | entertainment | Netflix Streaming
https://www.spotify.com | safe | music | Spotify Music Service
https://www.reddit.com | safe | social_news | Reddit Social News
https://www.paypal.com | safe | financial | PayPal Payment Service

## PHISHING URLs (Malicious Websites)
http://paypal-security-center.com | phishing | financial_scam | Fake PayPal Security
http://microsoft-account-verification.com | phishing | account_scam | Fake Microsoft Verification
http://facebook-login-security.com | phishing | social_scam | Fake Facebook Login
http://amazon-order-confirmations.com | phishing | ecommerce_scam | Fake Amazon Orders
http://bank-america-online.com | phishing | banking_scam | Fake Bank of America
http://gmail-account-security.com | phishing | email_scam | Fake Gmail Security
http://netflix-billing-update.com | phishing | subscription_scam | Fake Netflix Billing
http://apple-id-verification.com | phishing | tech_scam | Fake Apple ID Verification
http://linkedin-premium-offer.com | phishing | professional_scam | Fake LinkedIn Premium
http://youtube-premium-free.com | phishing | entertainment_scam | Fake YouTube Premium
http://instagram-verify-account.com | phishing | social_scam | Fake Instagram Verification
http://twitter-account-lock.com | phishing | social_scam | Fake Twitter Lock
http://spotify-premium-free.com | phishing | music_scam | Fake Spotify Premium

## SUSPICIOUS URLs (Potentially Malicious)
http://tinyurl.com/xyz123 | suspicious | url_shortener | Suspicious Shortened URL
http://bit.ly/phishing-test | suspicious | url_shortener | Bit.ly Phishing Test
https://example.com/login | suspicious | unknown_domain | Unknown Domain Login
http://123.456.789.0/login | suspicious | ip_address | IP Address Login
https://free-microsoft-office.com | suspicious | fake_offer | Fake Microsoft Office
http://verify-paypal-account.com | suspicious | fake_verification | Fake PayPal Verify
https://secure-facebook-login.com | suspicious | fake_security | Fake Facebook Security
http://amazon-gift-card-winner.com | suspicious | fake_promotion | Fake Amazon Gift Card
https://netflix-free-month.com | suspicious | fake_offer | Fake Netflix Free Month
http://apple-iphone-winner.com | suspicious | fake_promotion | Fake iPhone Winner
"""
        
        with open(f"{self.base_dir}/urls.txt", "w") as f:
            f.write(urls_data)
        print("URLs dataset file created")
    
    def generate_qr_codes(self):
        """Generate QR codes for testing"""
        print("Generating QR codes...")
        
        # Safe URLs
        safe_urls = [
            "https://www.google.com",
            "https://www.facebook.com", 
            "https://www.github.com",
            "https://www.wikipedia.org",
            "https://www.youtube.com",
            "https://www.paypal.com",
            "https://www.amazon.com",
            "https://www.linkedin.com"
        ]
        
        # Phishing URLs
        phishing_urls = [
            "http://paypal-security-center.com",
            "http://microsoft-account-verification.com",
            "http://facebook-login-security.com", 
            "http://amazon-order-confirmations.com",
            "http://bank-america-online.com",
            "http://gmail-account-security.com",
            "http://netflix-billing-update.com",
            "http://apple-id-verification.com"
        ]
        
        # Suspicious URLs
        suspicious_urls = [
            "http://tinyurl.com/xyz123",
            "http://bit.ly/phishing-test",
            "https://example.com/login",
            "http://123.456.789.0/login",
            "https://free-microsoft-office.com",
            "http://verify-paypal-account.com"
        ]
        
        # Generate QR codes for each category
        for i, url in enumerate(safe_urls):
            self.create_qr_code(url, f"{self.base_dir}/qr_codes/safe/safe_{i+1}.png", "SAFE")
        
        for i, url in enumerate(phishing_urls):
            self.create_qr_code(url, f"{self.base_dir}/qr_codes/phishing/phishing_{i+1}.png", "PHISHING")
        
        for i, url in enumerate(suspicious_urls):
            self.create_qr_code(url, f"{self.base_dir}/qr_codes/suspicious/suspicious_{i+1}.png", "SUSPICIOUS")
        
        print("✅ QR codes generated")
    
    def create_qr_code(self, url, filename, label):
        """Create a single QR code with label"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Add label
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("arial.ttf", 12)
        except:
            font = ImageFont.load_default()
        
        # Add label text
        text = label
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        # Create space for label
        new_img = Image.new('RGB', (img.width, img.height + text_height + 10), 'white')
        new_img.paste(img, (0, 0))
        
        # Add label
        draw = ImageDraw.Draw(new_img)
        text_x = (new_img.width - text_width) // 2
        text_y = img.height + 5
        draw.text((text_x, text_y), text, fill="black", font=font)
        
        new_img.save(filename)
    
    def generate_text_images(self):
        """Generate images with text for OCR testing"""
        print("🖼️ Generating text images...")
        
        # Safe URLs in images
        safe_texts = [
            "Visit our website: https://www.google.com",
            "Follow us on: https://www.facebook.com/example",
            "Check out our code: https://github.com/user/project",
            "Learn more: https://www.wikipedia.org/wiki/Phishing",
            "Watch tutorial: https://www.youtube.com/watch?v=example",
            "Shop now: https://www.amazon.com/deals",
            "Connect: https://www.linkedin.com/in/example",
            "Pay securely: https://www.paypal.com/payment"
        ]
        
        # Phishing URLs in images
        phishing_texts = [
            "URGENT: Update account http://paypal-security-center.com",
            "Security alert: http://microsoft-account-verification.com",
            "Verify identity: http://facebook-login-security.com",
            "Order confirmation: http://amazon-order-confirmations.com",
            "Bank login required: http://bank-america-online.com",
            "Email security: http://gmail-account-security.com",
            "Billing issue: http://netflix-billing-update.com",
            "Apple ID alert: http://apple-id-verification.com"
        ]
        
        # Text without URLs
        text_only = [
            "This is a test image with no URLs. Just plain text for OCR testing.",
            "Welcome to our phishing detection system. Stay safe online!",
            "Computer security is important. Always verify website URLs.",
            "Phishing attacks try to steal your personal information.",
            "Never click on suspicious links in emails or messages.",
            "Protect your passwords and personal data online.",
            "Always check the URL before entering login details.",
            "Use two-factor authentication when available."
        ]
        
        # Generate images
        for i, text in enumerate(safe_texts):
            self.create_text_image(text, f"{self.base_dir}/images/safe/safe_url_{i+1}.png", "SAFE")
        
        for i, text in enumerate(phishing_texts):
            self.create_text_image(text, f"{self.base_dir}/images/phishing/phishing_url_{i+1}.png", "PHISHING")
        
        for i, text in enumerate(text_only):
            self.create_text_image(text, f"{self.base_dir}/images/text/text_only_{i+1}.png", "TEXT")
        
        print("✅ Text images generated")
    
    def create_text_image(self, text, filename, category):
        """Create an image with text"""
        width, height = 400, 200
        img = Image.new('RGB', (width, height), 'white')
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.truetype("arial.ttf", 14)
        except:
            font = ImageFont.load_default()
        
        # Wrap text
        lines = textwrap.wrap(text, width=40)
        y_position = 20
        line_height = 25
        
        for line in lines:
            text_bbox = draw.textbbox((0, 0), line, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            x_position = (width - text_width) // 2
            draw.text((x_position, y_position), line, fill="black", font=font)
            y_position += line_height
        
        # Add category
        try:
            category_font = ImageFont.truetype("arial.ttf", 10)
        except:
            category_font = ImageFont.load_default()
        
        category_text = f"Category: {category}"
        category_bbox = draw.textbbox((0, 0), category_text, font=category_font)
        category_width = category_bbox[2] - category_bbox[0]
        category_x = (width - category_width) // 2
        category_y = height - 20
        draw.text((category_x, category_y), category_text, fill="gray", font=category_font)
        
        img.save(filename)
    
    def generate_mockups(self):
        """Generate phishing page mockups"""
        print("🎨 Generating phishing mockups...")
        
        mockups = [
            {
                "title": "PayPal Login",
                "url": "http://paypal-security-center.com",
                "fields": ["Email", "Password", "Security Code"],
                "color": "#0070ba"
            },
            {
                "title": "Microsoft Account",
                "url": "http://microsoft-account-verification.com",
                "fields": ["Email", "Password", "Phone Number"],
                "color": "#00a4ef"
            },
            {
                "title": "Facebook Security",
                "url": "http://facebook-login-security.com",
                "fields": ["Email or Phone", "Password"],
                "color": "#1877f2"
            },
            {
                "title": "Amazon Order",
                "url": "http://amazon-order-confirmations.com",
                "fields": ["Email", "Password", "Order Number"],
                "color": "#ff9900"
            }
        ]
        
        for i, mockup in enumerate(mockups):
            self.create_mockup(mockup, f"{self.base_dir}/mockups/phishing_mockup_{i+1}.png")
        
        print("✅ Mockups generated")
    
    def create_mockup(self, mockup, filename):
        """Create a phishing page mockup"""
        width, height = 500, 400
        img = Image.new('RGB', (width, height), '#f5f5f5')
        draw = ImageDraw.Draw(img)
        
        try:
            title_font = ImageFont.truetype("arial.ttf", 18)
            field_font = ImageFont.truetype("arial.ttf", 12)
            url_font = ImageFont.truetype("arial.ttf", 10)
        except:
            title_font = ImageFont.load_default()
            field_font = ImageFont.load_default()
            url_font = ImageFont.load_default()
        
        # Title
        title_bbox = draw.textbbox((0, 0), mockup["title"], font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        draw.text(((width - title_width) // 2, 30), mockup["title"], fill="black", font=title_font)
        
        # URL bar
        url_text = mockup["url"]
        url_bbox = draw.textbbox((0, 0), url_text, font=url_font)
        url_width = url_bbox[2] - url_bbox[0]
        draw.rectangle([50, 70, width-50, 100], outline="black", width=2)
        draw.text(((width - url_width) // 2, 80), url_text, fill="black", font=url_font)
        
        # Form fields
        y_position = 130
        for field in mockup["fields"]:
            draw.text([50, y_position], f"{field}:", fill="black", font=field_font)
            draw.rectangle([50, y_position + 20, width-50, y_position + 45], outline="black", width=1)
            y_position += 55
        
        # Login button
        button_text = "Log In"
        button_bbox = draw.textbbox((0, 0), button_text, font=title_font)
        button_width = button_bbox[2] - button_bbox[0]
        button_x = (width - button_width) // 2 - 40
        button_y = y_position + 10
        draw.rectangle([button_x, button_y, button_x + 80, button_y + 30], fill=mockup["color"])
        draw.text(((width - button_width) // 2, button_y + 5), button_text, fill="white", font=title_font)
        
        img.save(filename)
    
    def create_info_file(self):
        """Create comprehensive info file"""
        info = """# PhishIt Testing Data Dataset

## 📁 Dataset Structure
```
testing_data/
├── urls.txt              # URL dataset with labels
├── qr_codes/             # QR code images
│   ├── safe/            # Safe website QR codes
│   ├── phishing/        # Phishing QR codes
│   └── suspicious/      # Suspicious QR codes
├── images/              # Test images for OCR
│   ├── safe/            # Images with safe URLs
│   ├── phishing/        # Images with phishing URLs
│   └── text/            # Text-only images (no URLs)
└── mockups/             # Phishing page mockups

```

## 🎯 Usage Instructions

### 1. URL Testing
- Use `testing_data/urls.txt` for direct URL input
- Contains 30+ URLs with labels: safe, phishing, suspicious
- Format: URL | Label | Category | Description

### 2. QR Code Testing
- Upload QR codes from `testing_data/qr_codes/` folders
- Each QR contains a URL from the corresponding category
- Categories: safe (8), phishing (8), suspicious (6)

### 3. Image OCR Testing
- Upload images from `testing_data/images/` folders
- **safe/**: Images with legitimate URLs (8 images)
- **phishing/**: Images with malicious URLs (8 images)  
- **text/**: Images with text but no URLs (8 images)

### 4. Mockup Testing
- `testing_data/mockups/` contains fake login pages
- Test OCR detection of URLs from phishing forms
- 4 different mockups (PayPal, Microsoft, Facebook, Amazon)

## 🏷️ Labels Explained

- **SAFE**: Legitimate websites and content
  - Should return: "SAFE"
  - Examples: google.com, facebook.com, github.com

- **PHISHING**: Known malicious content
  - Should return: "PHISHING DETECTED"  
  - Examples: fake PayPal, Microsoft verification

- **SUSPICIOUS**: Potentially harmful content
  - Should return: "PHISHING DETECTED"
  - Examples: short URLs, IP addresses

- **TEXT**: Text without URLs
  - Should return: "No URL detected"
  - Examples: General text, no links

## 🧪 Testing Workflow

1. **Start with URLs**: Test direct URL input using urls.txt
2. **Test QR codes**: Upload QR codes to test QR scanning
3. **Test images**: Upload images to test OCR functionality
4. **Test mockups**: Upload phishing page mockups for advanced testing

## 📊 Expected Results

| Test Type | Safe | Phishing | Suspicious | Text |
|-----------|------|----------|-----------|------|
| URL Input | SAFE | PHISHING DETECTED | PHISHING DETECTED | - |
| QR Code | SAFE | PHISHING DETECTED | PHISHING DETECTED | - |
| Image OCR | SAFE | PHISHING DETECTED | PHISHING DETECTED | No URL detected |

## 🚀 Quick Test Commands

```bash
# Generate testing data
python testing_data.py

# List all files
ls -la testing_data/

# Test with Flask app
python app.py
# Then upload files from testing_data/ directory
```

## 📈 Statistics

- **Total URLs**: 30+ (13 safe, 13 phishing, 6 suspicious)
- **QR Codes**: 22 (8 safe, 8 phishing, 6 suspicious)
- **Images**: 24 (8 safe, 8 phishing, 8 text-only)
- **Mockups**: 4 (phishing login pages)

This comprehensive dataset covers all testing scenarios for the PhishIt detection system!
"""
        
        with open(f"{self.base_dir}/README.md", "w") as f:
            f.write(info)
        print("✅ Info file created")
    
    def generate_all(self):
        """Generate all testing data"""
        print("🔧 Creating Complete PhishIt Testing Dataset")
        print("=" * 50)
        
        self.generate_urls_file()
        self.generate_qr_codes()
        self.generate_text_images()
        self.generate_mockups()
        self.create_info_file()
        
        print("\n🎉 Testing Dataset Generation Complete!")
        print("=" * 50)
        print("📁 Dataset Location: testing_data/")
        print("📊 Total Files Created:")
        print("  - URLs: 30+ in urls.txt")
        print("  - QR Codes: 22 images")
        print("  - Text Images: 24 images")
        print("  - Mockups: 4 images")
        print("  - Documentation: README.md")
        print("\n🚀 Ready for Testing!")
        print("1. Start Flask app: python app.py")
        print("2. Open http://127.0.0.1:5000")
        print("3. Upload files from testing_data/ directory")

if __name__ == "__main__":
    generator = TestingDataGenerator()
    generator.generate_all()
