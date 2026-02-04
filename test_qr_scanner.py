#!/usr/bin/env python3
"""
Test QR code scanning functionality
"""

import cv2
from pyzbar import pyzbar
import os

def test_qr_scanning():
    """Test if QR code scanning works"""
    print("Testing QR code scanning...")
    
    # Check if dependencies are available
    try:
        import cv2
        print("✅ OpenCV is available")
    except ImportError:
        print("❌ OpenCV not installed")
        return False
    
    try:
        from pyzbar import pyzbar
        print("✅ Pyzbar is available")
    except ImportError:
        print("❌ Pyzbar not installed")
        return False
    
    # Test QR scanning on a sample image (if available)
    uploads_dir = "uploads"
    if os.path.exists(uploads_dir):
        files = os.listdir(uploads_dir)
        image_files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
        
        if image_files:
            print(f"\n📁 Found {len(image_files)} image(s) in uploads folder")
            for img_file in image_files:
                print(f"   Testing: {img_file}")
                image_path = os.path.join(uploads_dir, img_file)
                
                try:
                    image = cv2.imread(image_path)
                    if image is not None:
                        qr_codes = pyzbar.decode(image)
                        if qr_codes:
                            for qr in qr_codes:
                                data = qr.data.decode('utf-8')
                                print(f"   ✅ QR Code found: {data}")
                        else:
                            print(f"   ⚠️  No QR codes found in image")
                    else:
                        print(f"   ❌ Could not read image")
                except Exception as e:
                    print(f"   ❌ Error: {e}")
        else:
            print("\n📁 No images found in uploads folder")
            print("   Upload an image with a QR code to test")
    else:
        print(f"\n📁 Uploads folder '{uploads_dir}' not found")
    
    return True

if __name__ == "__main__":
    print("🔍 QR Code Scanner Test")
    print("=" * 40)
    test_qr_scanning()
    print("\n✅ QR scanning dependencies are working!")
    print("📝 Note: OCR (text extraction) requires Tesseract OCR to be installed")
