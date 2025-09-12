import streamlit as st

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Knowledge base
knowledge_base = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! Ask me anything.",
    "bye": "Goodbye! Have a nice day!",
    "how are you": "I'm a bot, but I'm doing great! How about you?",
    "weather": "I can't check real-time weather, but make sure to stay safe!",
    "python": "Python is a popular programming language used for web, data, AI, and more.",
    "java": "Java is a widely-used programming language for enterprise apps.",
}

# Streamlit UI
st.set_page_config(page_title="💬 Local QA Chatbot", layout="centered")
st.markdown("<h1 style='text-align:center;'>🤖 Local QA Chatbot</h1>", unsafe_allow_html=True)

# User input
user_input = st.text_input("💬 Type your message and press Enter:").lower()

# Function to get answer
def get_answer(question):
    for key in knowledge_base:
        if key in question:
            return knowledge_base[key]
    return "Sorry, I don't know the answer to that yet."

# Process input
if user_input:
    answer = get_answer(user_input)
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", answer))

# Display chat history
for sender, message in st.session_state.chat_history:
    st.markdown(f"**{sender}:** {message}")

st.markdown("---")
st.markdown("<p style='text-align:center; font-size:13px; color:gray;'>Developed using Python & Streamlit</p>", unsafe_allow_html=True)

# for run the app --> streamlit run app.py