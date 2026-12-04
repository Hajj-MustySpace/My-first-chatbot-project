import random
import datetime
import re

print("Bot: Hello! I'm Chatbot, built by Hajj on Linux!")
print("Bot: Type 'bye' to exit, 'help' for what I can do.")

name = ""
jokes = [
    "Why did the hacker break up with the internet? There was no connection!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "What do you call a fish without eyes? A fsh!"
]

def check_password(pwd):
    score = 0
    tips = []
    if len(pwd) >= 8:
        score += 1
    else:
        tips.append("make it at least 8 characters")
    if re.search(r"[A-Z]", pwd):
        score += 1
    else:
        tips.append("add a CAPITAL letter")
    if re.search(r"[a-z]", pwd):
        score += 1
    else:
        tips.append("add a small letter")
    if re.search(r"[0-9]", pwd):
        score += 1
    else:
        tips.append("add a number")
    if re.search(r"[!@#$%^&*]", pwd):
        score += 1
    else:
        tips.append("add a symbol like ! @ #")
    return score, tips

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Bot: Bye! Stay safe online!")
        break
    elif "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you today?")
    elif "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip().title()
        print(f"Bot: Nice to meet you, {name}!")
    elif "cia" in user_input or "triad" in user_input:
        print("Bot: CIA Triad = Confidentiality (keep secrets), Integrity (no tampering), Availability (always accessible).")
    elif "phishing" in user_input:
        print("Bot: Phishing is a fake email/message that tricks you to click a link and steal your password.")
    elif "white hat" in user_input or "black hat" in user_input or "gray hat" in user_input:
        print("Bot: White Hat = good hacker. Black Hat = bad hacker. Gray Hat = in-between.")
    elif "man in the middle" in user_input or "man-in-the-middle" in user_input:
        print("Bot: Man-in-the-Middle is when a hacker spies between you and WiFi. Use VPN on public WiFi.")
    elif "dos" in user_input or "denial of service" in user_input:
        print("Bot: DoS Attack floods a website so nobody can use it.")
    elif "check password" in user_input or "password" in user_input:
        pwd = input("Bot: Type a password to check (it won't be saved): ")
        score, tips = check_password(pwd)
        if score == 5:
            print("Bot: STRONG password! 5/5 - Hacker will cry trying to break this!")
        elif score >= 3:
            print(f"Bot: MEDIUM password {score}/5. To make it stronger: {', '.join(tips)}")
        else:
            print(f"Bot: WEAK password! {score}/5. Hackers can break this easily. Fix: {', '.join(tips)}")
    elif "linux" in user_input or "ls" in user_input or "pwd" in user_input or "cd" in user_input:
        print("Bot: Linux Basics: pwd = where am I? | ls = what is here? | cd folder = go inside | cd .. = go back | clear = clean screen")
    elif "what is my name" in user_input:
        if name:
            print(f"Bot: Your name is {name}, of course!")
        else:
            print("Bot: You haven't told me your name yet. Say 'my name is...'")
    elif "name" in user_input:
        print("Bot: I'm Chatbot, built by Hajj on Linux!")
    elif "how are you" in user_input:
        print("Bot: I'm doing great, running on your Linux VM!")
    elif "joke" in user_input:
        print(f"Bot: {random.choice(jokes)}")
    elif "time" in user_input:
        now = datetime.datetime.now().strftime("%H:%M")
        print(f"Bot: The time is {now}")
    elif "date" in user_input:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        print(f"Bot: Today is {today}")
    elif "help" in user_input:
        print("Bot: Try: 'check password', 'what is linux', 'what is cia', 'tell me a joke', 'what is my name'")
    elif "thank" in user_input:
        print("Bot: You're welcome!")
    else:
        print("Bot: Interesting! Tell me more... Type 'help' for ideas.")
