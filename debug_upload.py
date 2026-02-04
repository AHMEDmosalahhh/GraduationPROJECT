#!/usr/bin/env python3
"""
Debug script to test file upload functionality
"""

import os
import cv2
from pyzbar import pyzbar
from PIL import Image
import pytesseract

def test_qr_scanning(image_path):
    """Test QR code scanning"""
    print(f"Testing QR scanning on: {image_path}")
    
    try:
        image = cv2.imread(image_path)
        if image is None:
            print("❌ Could not read image with OpenCV")
            return None
        
        print("✅ Image loaded successfully")
        print(f"   Image shape: {image.shape}")
        
        # Decode QR codes
        qr_codes = pyzbar.decode(image)
        print(f"   QR codes found: {len(qr_codes)}")
        
        if qr_codes:
            for i, qr in enumerate(qr_codes):
                qr_data = qr.data.decode('utf-8')
                print(f"   QR Code {i+1}: {qr_data}")
                return qr_data
        else:
            print("   No QR codes detected")
            return None
            
    except Exception as e:
        print(f"❌ QR scanning error: {e}")
        return None

def test_ocr(image_path):
    """Test OCR functionality"""
    print(f"Testing OCR on: {image_path}")
    
    try:
        image = Image.open(image_path)
        print("✅ Image loaded with PIL")
        
        # Test Tesseract
        try:
            text = pytesseract.image_to_string(image)
            print(f"✅ OCR completed")
            print(f"   Extracted text: '{text.strip()}'")
            return text
        except Exception as e:
            print(f"❌ OCR error: {e}")
            return None
            
    except Exception as e:
        print(f"❌ PIL error: {e}")
        return None

def main():
    uploads_dir = "uploads"
    
    if not os.path.exists(uploads_dir):
        print(f"❌ Uploads directory '{uploads_dir}' not found")
        return
    
    files = os.listdir(uploads_dir)
    image_files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
    
    if not image_files:
        print("❌ No image files found in uploads directory")
        return
    
    print(f"📁 Found {len(image_files)} image(s)")
    
    for img_file in image_files:
        print(f"\n{'='*50}")
        print(f"Testing: {img_file}")
        print(f"{'='*50}")
        
        image_path = os.path.join(uploads_dir, img_file)
        
        # Test QR scanning
        qr_result = test_qr_scanning(image_path)
        
        # Test OCR
        ocr_result = test_ocr(image_path)
        
        print(f"\n📋 Results for {img_file}:")
        print(f"   QR Code: {'Found' if qr_result else 'Not found'}")
        print(f"   OCR: {'Success' if ocr_result else 'Failed'}")

if __name__ == "__main__":
    main()
