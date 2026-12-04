import datetime
import random

print("Hello! I'm your smarter chatbot. Type 'bye' to exit.")
print("Type 'quiz' to start quiz, 'help' to see topics.")
name = input("Bot: What's your name? ")
print(f"Bot: Nice to meet you, {name}!")

# Quiz questions
questions = [
    ("What is phishing? a) fake email to steal password b) a fish c) a game", "a"),
    ("What does firewall do? a) blocks bad traffic b) makes fire c) speeds internet", "a"),
    ("What is malware? a) bad software b) good software c) hardware", "a"),
    ("What is 2FA? a) two-factor authentication b) two fast apps c) two files", "a"),
    ("What is ransomware? a) locks files for money b) free software c) antivirus", "a"),
]

while True:
    user = input("You: ").lower()

    if user == "bye":
        print(f"Bot: Bye {name}! See you again.")
        break
    elif user == "quiz":
        print("Bot: Let's start quiz! Type a, b or c")
        score = 0
        random.shuffle(questions)
        for q, correct in questions:
            print(f"Bot: {q}")
            ans = input("You: ").lower().strip()
            if ans == correct:
                print("Bot: Correct! ✅")
                score += 1
            else:
                print(f"Bot: Wrong. Correct answer is {correct}")
        print(f"Bot: Quiz done {name}! You got {score}/5")
        if score == 5:
            print("Bot: Perfect! You are ready for Cisco!")
        elif score >= 3:
            print("Bot: Good job! Keep practicing.")
        else:
            print("Bot: Don't worry, type 'help' to learn then try again.")
    elif "phis" in user:
        print("Bot: Phishing is a fake email/website that tricks you to give password. Never click strange links!")
    elif "malware" in user or "virus" in user:
        print("Bot: Malware is bad software like virus, worm, ransomware. Always update your system.")
    elif "firewall" in user:
        print("Bot: A firewall is like a security guard - it blocks bad traffic and allows good traffic.")
    elif "password" in user:
        print("Bot: Use long password, 12+ characters, mix letters, numbers, symbols. And turn on 2FA!")
    elif "hacker" in user:
        print("Bot: A hacker breaks into systems. Ethical hackers help fix them - that's what you're learning!")
    elif "ransomware" in user or "ransom" in user:
        print("Bot: Ransomware locks your files and asks for money. Never pay! Always backup your files.")
    elif "social engineering" in user or "social" in user:
        print("Bot: Social engineering is tricking people, not computers. Example: fake call from 'bank' asking for OTP.")
    elif "2fa" in user or "two factor" in user or "authentication" in user:
        print("Bot: 2FA = Two-Factor Authentication. Password + OTP code. Turn it ON for WhatsApp, Gmail, everything!")
    elif "vpn" in user:
        print("Bot: VPN hides your location and encrypts your internet. Good for public WiFi, but use trusted VPN only.")
    elif user == "hello" or user == "hi":
        print(f"Bot: Hello {name}! How are you?")
    elif "how are you" in user:
        print("Bot: I'm doing great! Learning with you.")
    elif "your name" in user:
        print("Bot: I'm Mustapha's Python chatbot.")
    elif "time" in user:
        now = datetime.datetime.now().strftime("%H:%M")
        print(f"Bot: The time is {now}")
    elif "joke" in user:
        print("Bot: Why did the computer go to the doctor? Because it had a virus!")
    elif "help" in user:
        print("Bot: Try: phishing, malware, firewall, password, hacker, ransomware, social engineering, 2fa, vpn, quiz, joke, bye")
    else:
        print(f"Bot: Hmm {name}, I don't know that yet. Type 'help' to see what I know.")
EOFcat > chatbot.py << 'EOF'
import datetime
import random

print("Hello! I'm your smarter chatbot. Type 'bye' to exit.")
print("Type 'quiz' to start quiz, 'help' to see topics.")
name = input("Bot: What's your name? ")
print(f"Bot: Nice to meet you, {name}!")

# Quiz questions
questions = [
    ("What is phishing? a) fake email to steal password b) a fish c) a game", "a"),
    ("What does firewall do? a) blocks bad traffic b) makes fire c) speeds internet", "a"),
    ("What is malware? a) bad software b) good software c) hardware", "a"),
    ("What is 2FA? a) two-factor authentication b) two fast apps c) two files", "a"),
    ("What is ransomware? a) locks files for money b) free software c) antivirus", "a"),
]

while True:
    user = input("You: ").lower()

    if user == "bye":
        print(f"Bot: Bye {name}! See you again.")
        break
    elif user == "quiz":
        print("Bot: Let's start quiz! Type a, b or c")
        score = 0
        random.shuffle(questions)
        for q, correct in questions:
            print(f"Bot: {q}")
            ans = input("You: ").lower().strip()
            if ans == correct:
                print("Bot: Correct! ✅")
                score += 1
            else:
                print(f"Bot: Wrong. Correct answer is {correct}")
        print(f"Bot: Quiz done {name}! You got {score}/5")
        if score == 5:
            print("Bot: Perfect! You are ready for Cisco!")
        elif score >= 3:
            print("Bot: Good job! Keep practicing.")
        else:
            print("Bot: Don't worry, type 'help' to learn then try again.")
    elif "phis" in user:
        print("Bot: Phishing is a fake email/website that tricks you to give password. Never click strange links!")
    elif "malware" in user or "virus" in user:
        print("Bot: Malware is bad software like virus, worm, ransomware. Always update your system.")
    elif "firewall" in user:
        print("Bot: A firewall is like a security guard - it blocks bad traffic and allows good traffic.")
    elif "password" in user:
        print("Bot: Use long password, 12+ characters, mix letters, numbers, symbols. And turn on 2FA!")
    elif "hacker" in user:
        print("Bot: A hacker breaks into systems. Ethical hackers help fix them - that's what you're learning!")
    elif "ransomware" in user or "ransom" in user:
        print("Bot: Ransomware locks your files and asks for money. Never pay! Always backup your files.")
    elif "social engineering" in user or "social" in user:
        print("Bot: Social engineering is tricking people, not computers. Example: fake call from 'bank' asking for OTP.")
    elif "2fa" in user or "two factor" in user or "authentication" in user:
        print("Bot: 2FA = Two-Factor Authentication. Password + OTP code. Turn it ON for WhatsApp, Gmail, everything!")
    elif "vpn" in user:
        print("Bot: VPN hides your location and encrypts your internet. Good for public WiFi, but use trusted VPN only.")
    elif user == "hello" or user == "hi":
        print(f"Bot: Hello {name}! How are you?")
    elif "how are you" in user:
        print("Bot: I'm doing great! Learning with you.")
    elif "your name" in user:
        print("Bot: I'm Mustapha's Python chatbot.")
    elif "time" in user:
        now = datetime.datetime.now().strftime("%H:%M")
        print(f"Bot: The time is {now}")
    elif "joke" in user:
        print("Bot: Why did the computer go to the doctor? Because it had a virus!")
    elif "help" in user:
        print("Bot: Try: phishing, malware, firewall, password, hacker, ransomware, social engineering, 2fa, vpn, quiz, joke, bye")
    else:
        print(f"Bot: Hmm {name}, I don't know that yet. Type 'help' to see what I know.")
