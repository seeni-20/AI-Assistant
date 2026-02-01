from flask import Flask, request, jsonify, render_template
import requests

print("🚀 Offline AI Chatbot Running with Ollama...")

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("projectui.html")


# Chat Route
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    try:
        # Send request to Ollama API
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": user_message,
                "stream": False   # ✅ IMPORTANT FIX
            }
        )

        # Convert response safely
        result = response.json()

        return jsonify({"reply": result["response"]})

    except Exception as e:
        return jsonify({"reply": "⚠️ Error: " + str(e)})


# Run Flask Server
if __name__ == "__main__":
    app.run(debug=True)
