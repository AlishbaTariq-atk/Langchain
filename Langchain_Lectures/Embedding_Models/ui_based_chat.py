import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()

# Configure Gemini
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash-latest")

# Simple Streamlit UI
st.title("Summary Tool")
user_input = st.text_input("Enter your prompt to get summary")

if st.button("Summarize"):
    if not user_input.strip():
        st.warning("Please enter some text")
    else:
        with st.spinner("Generating..."):
            try:
                # Small delay to prevent rate limits
                time.sleep(1)
                
                # Get response
                response = model.generate_content(user_input)
                
                # Display result
                st.write(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("Please try again in a moment")