from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
CORS(app)

# 🔑 OpenAI API KEY
OPENAI_KEY = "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"

# 🔥 Route voor ChatGPT chatbot
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    headers = {
        "Authorization": f"Bearer {OPENAI_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-3.5-turbo",
        "messages": [
            {"role": "system", "content": "Je bent BOOGIE, een vriendelijke chatbot voor IKRABOUW."},
            {"role": "user", "content": user_message}
        ],
        "max_tokens": 200
    }

    response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=data)
    return jsonify(response.json())


# 📩 Route voor contactformulier → stuurt naar jouw Gmail
@app.route("/contact", methods=["POST"])
def contact():
    data = request.json
    naam = data["naam"]
    email = data["email"]
    telefoon = data["telefoon"]

    msg = EmailMessage()
    msg.set_content(f"""Nieuwe contactaanvraag via BOOGIE:

Naam: {naam}
Email: {email}
Telefoon: {telefoon}
""")
    msg["Subject"] = "📩 Nieuw bericht van IKRABOUW Chatbot"
    msg["From"] = "kullapcitalha2@gmail.com"
    msg["To"] = "kullapcitalha2@gmail.com"

    # Gmail SMTP versturen
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("kullapcitalha2@gmail.com", "JOUW-APP-PASSWORD-HIER")   # ← komt zo
        smtp.send_message(msg)

    return jsonify({"status": "sent"})
    

if __name__ == "__main__":
    app.run(port=5000)
