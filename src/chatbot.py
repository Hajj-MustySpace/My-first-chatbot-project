import random
import datetime

print("Bot: Hello! I'm Chatbot, built by Hajj on Linux!")
print("Bot: Type 'bye' to exit, 'help' for what I can do.")

name = ""
jokes = [
    "Why did the hacker break up with the internet? There was no connection!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "What do you call a fish without eyes? A fsh!"
]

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
        print("Bot: CIA Triad = Confidentiality (keep secrets), Integrity (no tampering), Availability (always accessible). It's the 3 pillars of cybersecurity.")
    elif "phishing" in user_input:
        print("Bot: Phishing is a fake email/message that tricks you to click a link and steal your password. Never click suspicious links!")
    elif "white hat" in user_input or "black hat" in user_input or "gray hat" in user_input:
        print("Bot: White Hat = good hacker who helps companies. Black Hat = bad hacker who steals. Gray Hat = in-between, finds bugs without permission.")
    elif "man in the middle" in user_input or "man-in-the-middle" in user_input:
        print("Bot: Man-in-the-Middle is when a hacker spies between you and WiFi. Use VPN on public WiFi to stop it.")
    elif "dos" in user_input or "denial of service" in user_input:
        print("Bot: DoS Attack floods a website so nobody can use it. It breaks Availability in the CIA Triad.")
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
        print("Bot: I can do: hello, tell a joke, tell time/date, remember your name, and chat!")
    elif "thank" in user_input:
        print("Bot: You're welcome!")
    else:
        print("Bot: Interesting! Tell me more... Type 'help' for ideas.")
