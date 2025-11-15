#!/usr/bin/env python3
"""Test Gemini API connection"""

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Check if API key is loaded
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ GEMINI_API_KEY not found in environment")
    exit(1)

print(f"✓ API key loaded (length: {len(api_key)})")
print(f"✓ API key starts with: {api_key[:10]}...")

# Test with google-generativeai directly
try:
    import google.generativeai as genai
    print("✓ google.generativeai imported successfully")
    
    genai.configure(api_key=api_key)
    print("✓ Gemini configured")
    
    # Try a simple request
    model = genai.GenerativeModel('gemini-1.5-flash')
    print("✓ Model created")
    
    response = model.generate_content("Say 'Hello!'")
    print(f"✓ API call successful!")
    print(f"\nResponse: {response.text}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
