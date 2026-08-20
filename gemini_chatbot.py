import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")
MODEL_NAME = "gemini-3-flash-preview"

genai.configure(api_key=API_KEY)
MODEL = genai.GenerativeModel(MODEL_NAME)

# response = MODEL.generate_content("Hello!")
# print(response.text)
def start_new_chat():
    chat_session = MODEL.start_chat(history=[])
    return chat_session

def send_message_to_chat(chat_session, user_text):
    response = chat_session.send_message(user_text)
    return response.text

chat_session = start_new_chat()
chat_history = []

while True:
    user_input = input("You: ")

    if user_input == "[EXIT]":
        break
    elif user_input == "[HISTORY]":
        for message in chat_history:
            print(message)
    else:
        reply = send_message_to_chat(chat_session, user_input)
        print("AI:", reply)
        chat_history.append(user_input)
