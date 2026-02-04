#!/usr/bin/env python3
"""
Test file upload processing
"""

import requests
import os

def test_file_upload():
    """Test file upload functionality"""
    url = "http://127.0.0.1:5000/predict"
    
    # Test with a simple file
    test_file_path = "test_qr.png"
    
    if not os.path.exists(test_file_path):
        print(f"Test file {test_file_path} not found")
        return False
    
    try:
        with open(test_file_path, 'rb') as f:
            files = {'qr-file': f}
            response = requests.post(url, files=files)
            
        print(f"Response status: {response.status_code}")
        print(f"Response text: {response.text[:500]}...")
        
        return response.status_code == 200
        
    except Exception as e:
        print(f"Error uploading file: {e}")
        return False

if __name__ == "__main__":
    print("Testing file upload...")
    test_file_upload()
