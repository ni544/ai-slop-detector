# import streamlit as st

# st.title("Hello World 🚀")
# st.write("App working hai!")
# import streamlit as st

# st.title("AI Slop Detector 🤖")

# text = st.text_area("Enter your text here:")

# def check_slop(text):
#     words = text.split()
    
#     if len(words) < 5:
#         return "❌ Too short (Slop)"
    
#     if len(set(words)) < len(words) / 2:
#         return "❌ Repetitive (Slop)"
    
#     return "✅ Good Content"

# if st.button("Check"):
#     if text.strip() == "":
#         st.write("⚠️ Please enter some text")
#     else:
#         result = check_slop(text)
#         st.write(result)
import streamlit as st

# Page config
st.set_page_config(page_title="AI Slop Detector", page_icon="🤖", layout="centered")

# Background + styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to right, #1f4037, #99f2c8);
        color: white;
    }
    h1 {
        text-align: center;
    }
    textarea {
        background-color: #ffffff !important;
        color: black !important;
        border-radius: 10px !important;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>🤖 AI Slop Detector</h1>", unsafe_allow_html=True)
st.write("### Detect low-quality or meaningless content easily!")

# Input
text = st.text_area("✍️ Enter your text here:")

# Logic
def check_slop(text):
    words = text.lower().split()
    
    if len(words) < 5:
        return "❌ Too short (Slop)", "red"
    
    if len(set(words)) < len(words) / 2:
        return "❌ Repetitive (Slop)", "orange"
    
    unique_ratio = len(set(words)) / len(words)
    if unique_ratio < 0.4:
        return "❌ Low diversity (Slop)", "orange"
    
    common_words = ["this", "that", "very", "good", "nice", "thing", "stuff"]
    common_count = sum(1 for w in words if w in common_words)
    
    if common_count > len(words) * 0.5:
        return "❌ Too generic (Slop)", "orange"
    
    return "✅ Good Content", "green"

# Button
if st.button("🔍 Check Now"):
    if text.strip() == "":
        st.warning("⚠️ Please enter some text")
    else:
        result, color = check_slop(text)
        st.markdown(f"<h3 style='color:{color}; text-align:center;'>{result}</h3>", unsafe_allow_html=True)

# Footer (your name 🔥)
st.markdown("---")
st.markdown("<p style='text-align:center;'>✨ Created by Nikunj ✨</p>", unsafe_allow_html=True)