import os, datetime, requests, hmac, hashlib
from flask import Flask, request, abort

app = Flask(__name__)
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "my_verify_token_123").strip()
WHATSAPP_TOKEN = os.environ.get("WHATSAPP_TOKEN", "").strip()
PHONE_NUMBER_ID = os.environ.get("PHONE_NUMBER_ID", "1561271423728371").strip()

def get_reply(user, name="friend"):
    user = user.lower().strip()
    if user == "bye":
        return f"Bye {name}! See you again."
    elif user == "quiz":
        return "Quiz coming soon on WhatsApp. Try: phishing, firewall, malware, password, help"
    elif "phis" in user:
        return "Phishing is a fake email/website that tricks you to give password. Never click strange links!"
    elif "malware" in user or "virus" in user:
        return "Malware is bad software like virus, worm, ransomware. Always update your system."
    elif "firewall" in user:
        return "A firewall is like a security guard - it blocks bad traffic and allows good traffic."
    elif "password" in user:
        return "Use long password, 12+ characters, mix letters, numbers, symbols. And turn on 2FA!"
    elif "hacker" in user:
        return "A hacker breaks into systems. Ethical hackers help fix them - that's what you're learning!"
    elif "ransom" in user:
        return "Ransomware locks your files and asks for money. Never pay! Always backup your files."
    elif "social" in user:
        return "Social engineering is tricking people, not computers. Example: fake call from 'bank' asking for OTP."
    elif "2fa" in user or "two factor" in user or "authentication" in user:
        return "2FA = Two-Factor Authentication. Password + OTP code. Turn it ON for WhatsApp, Gmail, everything!"
    elif "vpn" in user:
        return "VPN hides your location and encrypts your internet. Good for public WiFi, but use trusted VPN only."
    elif user in ("hello", "hi"):
        return f"Hello {name}! How are you? Type 'help' to see topics."
    elif "how are you" in user:
        return "I'm doing great! Learning with you."
    elif "your name" in user:
        return "I'm Mustapha's Python chatbot."
    elif "time" in user:
        return f"The time is {datetime.datetime.now().strftime('%H:%M')}"
    elif "joke" in user:
        return "Why did the computer go to the doctor? Because it had a virus!"
    elif "help" in user:
        return "Try: phishing, malware, firewall, password, hacker, ransomware, social engineering, 2fa, vpn, joke, bye"
    else:
        return f"Hmm {name}, I don't know that yet. Type 'help' to see what I know."

def send_message(to, text):
    url = f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {WHATSAPP_TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text}}
    r = requests.post(url, headers=headers, json=data)
    print("Send reply:", r.status_code, r.text, flush=True)

def verify_signature():
    app_secret = os.environ.get("META_APP_SECRET")
    signature = request.headers.get("X-Hub-Signature-256", "")
    if not app_secret or not signature:
        return False
    expected = "sha256=" + hmac.new(
        app_secret.encode(),
        request.get_data(),
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature)

@app.route("/", methods=["GET"])
def home():
    return "Chatbot is live", 200

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge"), 200
    return "Wrong token", 403
    if not verify_signature():
        print("Invalid signature - rejected")
        abort(403)
        
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}
    print("Incoming:", data, flush=True)
    try:
        value = data["entry"][0]["changes"][0]["value"]
        if "messages" in value:
            msg = value["messages"][0]
            sender = msg["from"]
            name = value.get("contacts", [{}])[0].get("profile", {}).get("name", "friend")
            text = msg.get("text", {}).get("body", "")
            if text:
                send_message(sender, get_reply(text, name))
    except Exception as e:
        print("Error:", e, flush=True)
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))