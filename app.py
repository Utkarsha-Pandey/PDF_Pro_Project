import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="YouTube Summarizer", page_icon="🎬")

def get_video_id(url):
    try:
        if "v=" in url:
            return url.split("v=")[1].split("&")[0]
        elif "youtu.be" in url:
            return url.split("/")[-1]
        else:
            return None
    except:
        return None

def get_transcript_text(video_id):
    try:
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        transcript = " ".join([i["text"] for i in transcript_list])
        return transcript
    except Exception as e:
        st.error(f"Error fetching transcript. The video might not have subtitles enabled. Error: {e}")
        return None

def generate_summary(transcript_text, api_key):
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash") 
        
        prompt = f"""
        You are a YouTube video summarizer. You will be taking the transcript text
        and summarizing the entire video and providing the important summary in points
        within 250 words. Please provide the summary of the text given here:  
        
        {transcript_text}
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error connecting to Gemini: {e}")
        return None

st.title("🎬 YouTube Video Summarizer")
st.write("Built with Google Gemini & Streamlit")

with st.sidebar:
    st.header("Settings")
    
    default_api_key = os.getenv("GOOGLE_API_KEY") if os.getenv("GOOGLE_API_KEY") else ""
    
    api_key = st.text_input("Enter Google Gemini API Key:", value=default_api_key, type="password")
    

youtube_link = st.text_input("Paste YouTube Video Link:")

if youtube_link:
    video_id = get_video_id(youtube_link)
    if video_id:
        st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", use_container_width=True)
    else:
        st.error("Invalid YouTube URL")

if st.button("Get Summary"):
    if not api_key:
        st.warning("Please enter your API Key in the sidebar first!")
    elif not youtube_link:
        st.warning("Please enter a YouTube Link!")
    else:
        with st.spinner("Extracting transcript and summarizing..."):
            transcript_text = get_transcript_text(video_id)

            if transcript_text:
                summary = generate_summary(transcript_text, api_key)
                
                if summary:
                    st.markdown("### Detailed Summary:")
                    st.write(summary)