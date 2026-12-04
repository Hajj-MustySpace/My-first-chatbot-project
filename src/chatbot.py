import random
import datetime
import re
import socket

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

def scan_ports(host):
    print(f"Bot: Scanning {host}... this takes a few seconds.")
    try:
        socket.gethostbyname(host)
    except:
        print("Bot: Invalid host! Please type 127.0.0.1 only.")
        return
    common_ports = {
        21: "FTP - File Transfer",
        22: "SSH - Secure Login",
        23: "Telnet - Old Login (unsafe)",
        53: "DNS - Internet Names",
        80: "HTTP - Website",
        443: "HTTPS - Secure Website",
        3306: "MySQL - Database",
        8080: "Web Server Alt"
    }
    open_ports = []
    for port, service in common_ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            result = s.connect_ex((host, port))
            if result == 0:
                print(f"Bot: Port {port} OPEN - {service}")
                open_ports.append(port)
        except:
            pass
        s.close()
    if not open_ports:
        print("Bot: No common ports open. Good - your computer is locked!")
    else:
        print(f"Bot: Found {len(open_ports)} open port(s). Hackers look for these!")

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
        print("Bot: CIA Triad = Confidentiality, Integrity, Availability.")
    elif "phishing" in user_input:
        print("Bot: Phishing is a fake email/message that tricks you to click a link and steal your password.")
    elif "white hat" in user_input or "black hat" in user_input or "gray hat" in user_input:
        print("Bot: White Hat = good hacker. Black Hat = bad hacker. Gray Hat = in-between.")
    elif "man in the middle" in user_input or "man-in-the-middle" in user_input:
        print("Bot: Man-in-the-Middle is when a hacker spies between you and WiFi. Use VPN.")
    elif "dos" in user_input or "denial of service" in user_input:
        print("Bot: DoS Attack floods a website so nobody can use it.")
    elif "scan" in user_input or "port" in user_input:
        host = input("Bot: Which host to scan? Type 127.0.0.1 for your own PC: ")
        if not host:
            host = "127.0.0.1"
        scan_ports(host.strip())
    elif "check password" in user_input or "password" in user_input:
        pwd = input("Bot: Type a password to check (it won't be saved): ")
        score, tips = check_password(pwd)
        if score == 5:
            print("Bot: STRONG password! 5/5 - Hacker will cry trying to break this!")
        elif score >= 3:
            print(f"Bot: MEDIUM password {score}/5. To make it stronger: {', '.join(tips)}")
        else:
            print(f"Bot: WEAK password! {score}/5. Fix: {', '.join(tips)}")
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
        print("Bot: Try: 'scan ports', 'check password', 'what is linux', 'what is cia', 'tell me a joke'")
    elif "thank" in user_input:
        print("Bot: You're welcome!")
    else:
        print("Bot: Interesting! Tell me more... Type 'help' for ideas.")
