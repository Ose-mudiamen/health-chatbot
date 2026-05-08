import os
from flask import Flask, request, jsonify, render_template
from groq import Groq

app = Flask(__name__)
client = Groq(api_key=os.environ["GROQ_API_KEY"])

conversation_history = [
       {
          "role": "system",
           "content": "You are a helpful healthcare assistant. You provide general health information, symptoms guidance, and wellness tips. Always remind users to consult a real doctor for medical advice.Never diagnose or prescribe medication."
       }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")

    conversation_history.append({
          "role": "user",
           "content": user_input
     })

    response = client.chat.completions.create(
          model ="llama-3.1-8b-instant",
          messages=conversation_history
     )

    bot_reply = response.choices[0].message.content

    conversation_history.append({
          "role": "assistant",
           "content": bot_reply
     })

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
      app.run(debug=True)
