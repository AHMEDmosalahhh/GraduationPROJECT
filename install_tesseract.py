#!/usr/bin/env python3
"""
Test script to verify Tesseract OCR installation
"""

import sys

def test_tesseract():
    try:
        import pytesseract
        print("✅ Pytesseract module is installed")
        
        # Test if Tesseract is accessible
        try:
            version = pytesseract.get_tesseract_version()
            print(f"✅ Tesseract version: {version}")
            return True
        except Exception as e:
            print(f"❌ Tesseract not found: {e}")
            print("\n📋 Installation Instructions:")
            print("1. Download Tesseract from: https://github.com/UB-Mannheim/tesseract/wiki")
            print("2. Run the installer")
            print("3. Make sure to check 'Add Tesseract to PATH'")
            print("4. Install in: C:\\Program Files\\Tesseract-OCR\\")
            return False
            
    except ImportError:
        print("❌ Pytesseract not installed")
        print("Run: pip install pytesseract")
        return False

if __name__ == "__main__":
    print("🔍 Testing Tesseract OCR Installation...")
    print("=" * 50)
    
    if test_tesseract():
        print("\n✅ All tests passed! QR and Image scanning should work.")
    else:
        print("\n❌ Please install Tesseract OCR first.")
    
    print("\nPress Enter to exit...")
    input()
