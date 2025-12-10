import streamlit as st


st.set_page_config(
    page_title="PDF & YouTube AI Tool",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Content Summarizer")
st.write("Welcome! Please select a tool to get started.")


col1, col2 = st.columns(2)

with col1:
    st.info("📄 **PDF Summarizer**")
    st.write("Upload a PDF document to get a concise summary using AI.")
    
    if st.button("Go to PDF Tool", use_container_width=True):
        st.switch_page("pages/1_PDF_Summarizer.py")

with col2:
    st.info("🎬 **YouTube Summarizer**")
    st.write("Paste a YouTube link to get a transcript and summary.")
    
    if st.button("Go to YouTube Tool", use_container_width=True):
        st.switch_page("pages/2_YouTube_Summarizer.py")

st.write("---")
st.caption("Powered by Google Gemini")