"""Flask entry point for the MyAI chat app."""

from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from services.ai_service import AIServiceError, get_ai_reply

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="Send a JSON object with a 'message' field."), 400

    message = payload.get("message")
    if not isinstance(message, str) or not message.strip():
        return jsonify(error="Message must be a non-empty string."), 400

    try:
        reply = get_ai_reply(message.strip())
    except AIServiceError as exc:
        return jsonify(error=str(exc)), 503

    return jsonify(reply=reply)


if __name__ == "__main__":
    app.run(debug=True)
