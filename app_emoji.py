import streamlit as st
from ai_model import predict_top_emojis_ai # Import the AI-based predictor
import time

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Emoji Predictor",
    page_icon="🤖",
    layout="centered"
)

# --- App Styling ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap');

    html, body, [class*="st-"] {
        font-family: 'Poppins', sans-serif;
    }

    .main {
        background-color: #f0f2f6;
    }

    .stTextInput > div > div > input {
        border-radius: 15px;
        border: 2px solid #e0e0e0;
        padding: 12px 18px;
        transition: border-color 0.3s, box-shadow 0.3s;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #6c63ff;
        box-shadow: 0 0 0 3px rgba(108, 99, 255, 0.2);
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .emoji-results-container {
        display: flex;
        justify-content: center;
        align-items: center;
        flex-wrap: wrap;
        gap: 20px;
        padding: 25px;
        background-color: white;
        border-radius: 20px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.08);
        margin-top: 25px;
        min-height: 120px;
        animation: fadeIn 0.5s ease-out;
    }

    .emoji-item {
        text-align: center;
    }

    .emoji {
        font-size: 55px;
        transition: transform 0.2s ease-in-out;
        display: inline-block; /* Ensures transform works correctly */
    }

    .emoji:hover {
        transform: scale(1.25);
    }

    .confidence-score {
        font-size: 14px;
        font-weight: 600;
        color: #6c63ff;
        margin-top: 5px; /* Adds a little space above the score */
    }
    
    .st-emotion-cache-16txtl3 {
        padding-top: 2rem;
    }

</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.header("About This App")
    st.write("""
    This Emoji Predictor is an AI-powered tool that suggests emojis based on the sentiment and context of your text.
    """)
    st.write("""
    **How it works:**
    - It uses a deep learning model trained on a large dataset of text-emoji pairs.
    - The model leverages pre-trained GloVe word embeddings to understand the meaning of words.
    - The final output is a list of the top 5 most likely emojis, ranked by the AI's confidence.
    """)
    st.markdown("---")
    st.subheader("Technology Stack")
    st.write("- **Streamlit** for the web interface")
    st.write("- **TensorFlow/Keras** for the model")
    st.write("- **Scikit-learn** for data processing")


# --- App Header ---
st.title("🤖 AI Emoji Predictor")
st.write("Feeling expressive? Type some text below and let the AI find the perfect emojis for you!")
st.markdown("---")


# --- User Input ---
user_input = st.text_input("Enter your text here:", "", placeholder="e.g., I am so excited for the party tonight!")

# --- Prediction and Display ---
if user_input:
    # Show a spinner while processing
    with st.spinner('✨ The AI is thinking...'):
        emojis_with_scores = predict_top_emojis_ai(user_input, top_k=5)
    
    # Create a clean, single-line HTML string for each emoji item
    emoji_html = ""
    for emoji, score in emojis_with_scores:
        emoji_html += f'<div class="emoji-item"><span class="emoji">{emoji}</span><p class="confidence-score">{score:.1%}</p></div>'
    
    # Display the emojis in a styled container
    st.markdown(f"<div class='emoji-results-container'>{emoji_html}</div>", unsafe_allow_html=True)
else:
    # Show a placeholder if there's no input
    st.markdown("<div class='emoji-results-container' style='display: flex; align-items: center; justify-content: center;'><p style='color: #888;'>Your emoji suggestions will appear here...</p></div>", unsafe_allow_html=True)

# --- Footer ---
st.markdown("---")
st.write("By Shaunak, Aryan, Saad, Sarthak and Abhineet.")

