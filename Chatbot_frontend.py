# =========================================================
# Minimalist Streamlit Chatbot Interface
# =========================================================
import streamlit as st
from streamlit_chat import message
import nltk
from PIL import Image
import json
import pickle
from keras.models import load_model
from chatbot_final_code import chatbot_response  # Backend logic

# ------------------ Setup ------------------
nltk.download('stopwords')
nltk.download("punkt")
nltk.download('wordnet')

im = Image.open('bot.jpg')
st.set_page_config(page_title="Career Buddy", page_icon=im, layout="centered")

# ------------------ Load Data ------------------
with open('intents3.json', 'r') as file:
    intents = json.load(file)
with open('words.pkl', 'rb') as file:
    words = pickle.load(file)
with open('classes.pkl', 'rb') as file:
    classes = pickle.load(file)
model = load_model('chatbot_model.h5')

# ------------------ Custom CSS ------------------
st.markdown("""
<style>
    body {
        background-color: #f8f9fa;
    }
    .chat-container {
        max-width: 700px;
        margin: auto;
        padding: 1rem;
        background-color: white;
        border-radius: 15px;
        box-shadow: 0px 4px 20px rgba(0, 0, 0, 0.05);
        height: 75vh;
        overflow-y: auto;
    }
    .stTextInput > div > div > input {
        border-radius: 20px;
        padding: 0.75rem;
    }
    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ------------------ Session State ------------------
if 'generated' not in st.session_state:
    st.session_state['generated'] = ["Hi, I'm Career Buddy 👋\nHow can I guide you today?"]
if 'past' not in st.session_state:
    st.session_state['past'] = ["Hello!"]

# ------------------ Chat Layout ------------------
st.title("🎓 Career Buddy")
st.markdown("##### Your personal AI career counselor")

chat_container = st.container()

# Chat history
with chat_container:
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    for i in range(len(st.session_state['generated'])):
        message(st.session_state['past'][i], is_user=True, key=str(i) + '_user', avatar_style="thumbs")
        message(st.session_state['generated'][i], key=str(i))
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ Input Box ------------------
user_input = st.text_input("Type your message here...", key="input", placeholder="Ask me about your career options...")

if user_input:
    response = chatbot_response(user_input)
    st.session_state.past.append(user_input)
    st.session_state.generated.append(response)
    st.experimental_rerun()
