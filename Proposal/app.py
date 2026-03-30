from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

i = 0

responses = [
    "are you sure?",
    "Think again:",
    "wow that was rude 😭",
    "Are you really really sure??",
    "please!! 🥺",
    "you are so mean 😤"
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/answer", methods=["POST"])
def answer():
    global i
    data = request.get_json()
    choice = data.get("choice", "")

    if choice.lower() == "yes":
        return jsonify({"reply": "HURRREEEYYY ❤️ I LOVE YOU <3"})
    elif choice.lower() == "no":
        reply = responses[i % len(responses)]
        i += 1
        return jsonify({"reply": reply})
    else:
        return jsonify({"reply": "Invalid choice!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)