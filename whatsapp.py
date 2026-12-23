import os
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return request.args.get("hub.challenge", "ok")
    data = request.get_json(force=True, silent=True) or {}
    print(data)
    return jsonify({"status": "received"})

@app.route("/", methods=["GET"])
def home():
    return "Bot is running on Ubuntu!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
