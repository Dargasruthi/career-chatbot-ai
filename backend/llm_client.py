import os
import logging   # 👈 ADD THIS
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_response(messages):
    try:
        logging.info(f"Conversation: {messages}")  # 👈 ADD THIS LINE HERE

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.7,
        )

        return completion.choices[0].message.content

    except Exception as e:
        logging.error(str(e))  # (optional but good practice)
        return f"Error: {str(e)}"