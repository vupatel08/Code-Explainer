"""
app.py
"""
import os
import time

import google.generativeai as genai
import streamlit as st

from utils import retrieve_github_repo_info

######################################################################
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", st.secrets['GOOGLE_API_KEY'])
GITHUB_TOKEN = os.getenv("GH_API_KEY", st.secrets['GH_API_KEY'])

genai.configure(api_key=GOOGLE_API_KEY)

######################################################################
if "repo" not in st.session_state:
    st.session_state.repo = None

######################################################################
def generate_response(prompt):
    stream = st.session_state.chat_model.send_message(prompt, stream=True)
    for chunk in stream:
        for char in chunk.text:
            time.sleep(0.01)
            yield char

######################################################################
st.set_page_config(
    page_title="Code Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        color: white;
        font-size: 3rem;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .input-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 1px solid #e9ecef;
        margin-bottom: 2rem;
    }
    .chat-container {
        background: white;
        border-radius: 10px;
        border: 1px solid #e9ecef;
        padding: 1rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #5a6fd8 0%, #6a4190 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# Header with gradient background
st.markdown('<div class="main-header"><h1>🔍 Code Analyzer</h1></div>', unsafe_allow_html=True)

# Input section with better styling
with st.container():
    st.markdown('<div class="input-section">', unsafe_allow_html=True)
    st.markdown("### 📥 Enter GitHub Repository URL")
    st.markdown("Paste a GitHub repository URL below to analyze its code structure and get AI-powered insights.")
    
    repo_box = st.empty()
    github_url = repo_box.text_input(
        "GitHub URL:",
        placeholder="https://github.com/username/repository",
        help="Enter the full GitHub repository URL you want to analyze"
    )
    st.markdown('</div>', unsafe_allow_html=True)

if "github.com" not in github_url:
    st.stop()

######################################################################
if st.session_state.repo is None:
    with st.spinner("🔍 Fetching repository information..."):
        st.session_state["repo"] = retrieve_github_repo_info(github_url, token=GITHUB_TOKEN)

    print(st.session_state["repo"])
    model = genai.GenerativeModel("gemini-1.5-pro-latest",
                                  system_instruction="You are a coding expert who analyses GitHub repos. "
                                                    "When replying, be succinct and polite. Avoid markdown title headers. "
                                                    "When citing files or variables, use backticks for markdown formatting."
                                                    f"Base your answers on this repo: {st.session_state.repo}")


    st.session_state.chat_model = model.start_chat(history=[])

######################################################################
if st.session_state["repo"] is not None:
    repo_box.empty()

    # Chat interface with better styling
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    st.markdown("### 💬 AI Code Analysis Chat")
    st.markdown("Ask me anything about the repository structure, code, or functionality!")
    
    # Store LLM generated responses
    if "messages" not in st.session_state.keys():
        st.session_state.messages = [{"role": "assistant", "content": "👋 Hello! I've analyzed the repository. How can I help you understand the code better?"}]

    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # User-provided prompt
    if prompt := st.chat_input("Ask a question about the repository..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

    # Generate a new response if last message is not from assistant
    if st.session_state.messages[-1]["role"] != "assistant":
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                response = generate_response(prompt) 
                st.write_stream(response) 
        message = {"role": "assistant", "content": response}
        st.session_state.messages.append(message)
    
    st.markdown('</div>', unsafe_allow_html=True)
