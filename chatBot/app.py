import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

def get_nebius_client():
    load_dotenv()
    api_key = os.getenv("NEBIUS_API_KEY")
    if not api_key:
        raise RuntimeError("Please set NEBIUS_API_KEY environment variable")
    client = InferenceClient(provider="nebius", api_key=api_key)
    return client

def ask_question(client, question: str, model: str = "openai/gpt-oss-20b"):
    """
    Send a user question to Nebius via HF InferenceClient and return the answer text.
    Change `model` to one that Nebius supports (chat/conversational).
    """
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": question}
        ],
        temperature=0.7,
        max_tokens=200,
    )

    message = resp.choices[0].message.content
    return message

def chat_loop():
    client = get_nebius_client()
    print("Nebius Q/A Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Bot: Bye!")
            break
        try:
            answer = ask_question(client, user_input)
            print("Bot:", answer)
        except Exception as e:
            print("Bot: Error:", e)

if __name__ == "__main__":
    chat_loop()
