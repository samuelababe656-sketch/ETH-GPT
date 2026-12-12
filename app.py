
import os
from flask import Flask, request, jsonify, send_from_directory
from openai import OpenAI

app = Flask(__name__, static_folder=".", static_url_path="")

# Connect to AI using a private API key
api_key = os.environ.get("OPENAI_API_KEY")

client = OpenAI(api_key=api_key) if api_key else None

MODEL = os.environ.get("OPENAI_MODEL", "gpt-5.5")


# HOME PAGE
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# AI CHAT API
@app.route("/api/chat", methods=["POST"])
def chat():

    if client is None:
        return jsonify({
            "error": "AI service is not configured."
        }), 503

    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({
            "error": "Please enter a message."
        }), 400

    if len(message) > 8000:
        return jsonify({
            "error": "Message is too long."
        }), 400

    try:
        response = client.responses.create(
            model=MODEL,
            instructions="""
            You are ETH GPT, a helpful AI assistant.
            Answer clearly, politely and accurately.
            Support English and Amharic.
            Help users with learning, coding,
            mathematics, science and general questions.
            """,
            input=message
        )

        return jsonify({
            "reply": response.output_text
        })

    except Exception as error:
        app.logger.exception("AI request failed")

        return jsonify({
            "error": "ETH GPT could not answer right now."
        }), 500


# START SERVER
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
