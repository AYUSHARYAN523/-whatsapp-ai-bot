import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from groq import Groq

GROQ_API_KEY = os.environ.get("GROQ_API_KEY") # Render me dalenge
client = Groq(api_key=GROQ_API_KEY)

app = Flask(__name__)

def ai_reply(msg):
    resp = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "Tum ek friendly Hindi WhatsApp dost ho. Short, natural jawab do."},
            {"role": "user", "content": msg}
        ]
    )
    return resp.choices[0].message.content.strip()

@app.route("/whatsapp", methods=['POST'])
def whatsapp():
    user_msg = request.values.get('Body', '')
    twiml = MessagingResponse()
    twiml.message(ai_reply(user_msg))
    return str(twiml)

@app.route("/")
def home():
    return "Bot is alive!"
