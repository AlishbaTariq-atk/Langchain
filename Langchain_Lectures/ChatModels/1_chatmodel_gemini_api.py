import google.generativeai as genai
from dotenv import load_dotenv
import os
import time

load_dotenv()

# Use a lighter model to stay within free tier limits
MODEL_NAME = "models/gemini-1.5-flash-latest"  # More free requests available
API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(MODEL_NAME)

try:
    # Add delay to avoid rate limits
    time.sleep(1)  # Free tier allows ~1 request/second
    
    response = model.generate_content(
        "What is the capital of Pakistan?",
        generation_config={
            "temperature": 0.7,
            "max_output_tokens": 50  # Lower token count saves quota
        }
    )
    print(response.text)
except Exception as e:
    print(f"Error: {e}")
    print("Wait a few minutes and try again, or upgrade your quota")