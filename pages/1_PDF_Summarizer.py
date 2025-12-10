import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import PyPDF2

load_dotenv()

st.set_page_config(page_title="PDF Summarizer", page_icon="📄")

def get_pdf_text(uploaded_file):
    text = ""
    try:
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            text += page.extract_text()
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return None
    return text

def generate_summary(text, api_key):
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
       
        prompt = f"""
        You are a helpful assistant. Please read the following text extracted from a PDF 
        and provide a detailed summary in bullet points. The summary should be within 300 words.
        
        Text:
        {text}
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error connecting to Gemini: {e}")
        return None

st.title("📄 PDF Document Summarizer")


with st.sidebar:
    st.header("Settings")
    default_api_key = os.getenv("GOOGLE_API_KEY") if os.getenv("GOOGLE_API_KEY") else ""
    api_key = st.text_input("Enter Google Gemini API Key:", value=default_api_key, type="password")

uploaded_file = st.file_uploader("Upload your PDF file", type=['pdf'])

if st.button("Summarize PDF"):
    if not api_key:
        st.warning("Please enter your API Key in the sidebar!")
    elif not uploaded_file:
        st.warning("Please upload a PDF file first!")
    else:
        with st.spinner("Reading PDF and summarizing..."):
            pdf_text = get_pdf_text(uploaded_file)
            
            if pdf_text:
                summary = generate_summary(pdf_text, api_key)
                if summary:
                    st.markdown("### 📝 Summary:")
                    st.write(summary)