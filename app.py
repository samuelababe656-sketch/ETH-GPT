
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder=".", static_url_path="")

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please type a message!"}), 400

    if len(message) > 8000:
        return jsonify({"reply": "Your message is too long."}), 400

    question = message.lower()

    if any(word in question for word in ["hello", "hi", "hey"]):
        reply = "Hello! Welcome to ETH GPT. How can I help you today?"

    elif "html" in question:
        reply = "HTML is used to create the structure of websites. It uses elements such as headings, paragraphs and links."

    elif "css" in question:
        reply = "CSS makes websites beautiful. It controls colors, layouts, fonts and spacing."

    elif "javascript" in question or "java" in question:
        reply = "JavaScript makes websites interactive. It can control buttons, menus and chat interfaces."

    elif "python" in question:
        reply = "Python is a programming language used for websites, automation, data science and AI."

    elif "who are you" in question:
        reply = "I am ETH GPT, your demonstration AI assistant!"

    elif "help" in question:
        reply = "I can demonstrate answers about HTML, CSS, JavaScript and Python. Try asking me a question!"

    else:
        reply = (
            "Thanks for asking ETH GPT! This is the free demo version. "
            "My answers are currently limited to predefined topics. "
            "A full AI connection can be added later."
        )

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
