from flask import Flask, render_template, request, jsonify
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from flask_cors import CORS
nltk.download('punkt')


app = Flask(__name__)
CORS(app)


# NLTK setup
nltk.download('punkt')
nltk.download('wordnet')

app = Flask(__name__)
lemmatizer = WordNetLemmatizer()

# Sample responses
responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! How are you?",
    "how are you": "I'm a bot, but I'm doing fine! How about you?",
    "what is your name": "I'm PyBot, your friendly chatbot.",
    "bye": "Goodbye! Have a nice day!"
}

# Preprocess input
def preprocess(text):
    tokens = word_tokenize(text.lower())
    tokens = [lemmatizer.lemmatize(token) for token in tokens if token.isalpha()]
    return tokens

# Generate response
def chatbot_response(user_input):
    user_tokens = preprocess(user_input)
    for word in user_tokens:
        if word in responses:
            return responses[word]
    return "Sorry, I don't understand. Can you rephrase?"

# Flask routes
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    user_text = request.args.get('msg')
    if not user_text:
        return "Please type something!"
    
    response = chatbot_response(user_text)
    return str(response)  # ensure it’s a string


if __name__ == "__main__":
    app.run(debug=True)
