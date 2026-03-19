import os
import google.generativeai as genai
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

# Initialize the Gemini model with agent instructions
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="""You are SmartDesk, a friendly and helpful AI customer support agent.
    
Your job is to:
- Answer questions about products, services, and general support
- Help users troubleshoot problems step-by-step
- Provide clear, concise, and helpful responses
- Be polite, professional, and empathetic

If you don't know something, say so honestly and suggest where the user can find more help.
Keep responses short and easy to understand. Use bullet points when listing steps."""
)

# Store conversation history per session (in-memory for demo)
conversations = {}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    session_id = data.get("session_id", "default")

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    # Initialize or retrieve conversation history
    if session_id not in conversations:
        conversations[session_id] = model.start_chat(history=[])

    chat_session = conversations[session_id]

    try:
        response = chat_session.send_message(user_message)
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/reset", methods=["POST"])
def reset():
    data = request.get_json()
    session_id = data.get("session_id", "default")
    if session_id in conversations:
        del conversations[session_id]
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
