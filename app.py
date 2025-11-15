import streamlit as st
from streamlit.components.v1 import html
import os

st.set_page_config(layout="centered")
st.title("UAserverOS 28")
st.markdown("---")

# --- Configuration ---
# Ensure index.html is in the same directory as app.py
HTML_FILE_PATH = "index.html"
# Set the size based on your Code.org project (320px x 450px)
APP_HEIGHT = 480
APP_WIDTH = 340 
# ---------------------

if os.path.exists(HTML_FILE_PATH):
    # Dynamically read the content of index.html
    with open(HTML_FILE_PATH, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    # Embed the HTML content using the Streamlit component
    # The 'scrolling=True' is helpful if your app is larger than the set height
    html(html_content, height=APP_HEIGHT, width=APP_WIDTH, scrolling=False)
    
else:
    st.error(f"Error: Could not find the file '{HTML_FILE_PATH}'. Make sure both 'app.py' and 'index.html' are committed to the repository.")
