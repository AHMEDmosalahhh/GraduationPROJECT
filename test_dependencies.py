#!/usr/bin/env python
"""Test script to verify QR code and image processing dependencies"""

print("Testing dependencies for QR code and image processing...")
print("=" * 60)

# Test opencv-python
try:
    import cv2
    print(f"✓ opencv-python installed - version: {cv2.__version__}")
    OPENCV_OK = True
except ImportError as e:
    print(f"✗ opencv-python NOT installed: {e}")
    OPENCV_OK = False

# Test pyzbar
try:
    from pyzbar import pyzbar
    print("✓ pyzbar installed")
    PYZBAR_OK = True
except ImportError as e:
    print(f"✗ pyzbar NOT installed: {e}")
    PYZBAR_OK = False

# Test pytesseract
try:
    import pytesseract
    print("✓ pytesseract installed")
    PYTESSERACT_OK = True
except ImportError as e:
    print(f"✗ pytesseract NOT installed: {e}")
    PYTESSERACT_OK = False

# Test Pillow
try:
    from PIL import Image
    print("✓ Pillow installed")
    PIL_OK = True
except ImportError as e:
    print(f"✗ Pillow NOT installed: {e}")
    PIL_OK = False

print("=" * 60)

if OPENCV_OK and PYZBAR_OK:
    print("✓ QR Code scanning: READY")
else:
    print("✗ QR Code scanning: NOT READY (missing dependencies)")

if PYTESSERACT_OK and PIL_OK:
    print("✓ Image OCR: READY")
    # Test if Tesseract is available
    try:
        pytesseract.get_tesseract_version()
        print("✓ Tesseract OCR engine: FOUND")
    except:
        print("⚠ Tesseract OCR engine: NOT FOUND (install separately)")
else:
    print("✗ Image OCR: NOT READY (missing dependencies)")

print("=" * 60)

