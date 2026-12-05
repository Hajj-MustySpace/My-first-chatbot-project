import random
import datetime
import re
import socket
import hashlib
import os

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

def scan_ports(host, quiet=False):
    if not quiet:
        print(f"Bot: Scanning {host}... this takes a few seconds.")
    try:
        socket.gethostbyname(host)
    except:
        print("Bot: Invalid host! Please type 127.0.0.1 only.")
        return 0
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
                if not quiet:
                    print(f"Bot: Port {port} OPEN - {service}")
                open_ports.append(port)
        except:
            pass
        s.close()
    if not quiet:
        if not open_ports:
            print("Bot: No common ports open. Good - your computer is locked!")
        else:
            print(f"Bot: Found {len(open_ports)} open port(s). Hackers look for these!")
    return len(open_ports)

def hash_password(pwd):
    md5_hash = hashlib.md5(pwd.encode()).hexdigest()
    sha256_hash = hashlib.sha256(pwd.encode()).hexdigest()
    print(f"Bot: MD5 fingerprint: {md5_hash}")
    print(f"Bot: SHA256 fingerprint: {sha256_hash}")
    print("Bot: Notice: Same password ALWAYS gives same fingerprint!")

def crack_hash(target_hash):
    print("Bot: Trying to crack like a hacker... checking common passwords...")
    common = ["123456", "password", "123456789", "qwerty", "12345", "admin", "letmein", "hajj", "12345678", "football", "iloveyou"]
    for word in common:
        if hashlib.md5(word.encode()).hexdigest() == target_hash.lower():
            print(f"Bot: CRACKED! Your password is: {word} - Too weak! Hacker got it in 1 second!")
            return
        if hashlib.sha256(word.encode()).hexdigest() == target_hash.lower():
            print(f"Bot: CRACKED! Your password is: {word} - Too weak! Hacker got it in 1 second!")
            return
    print("Bot: Could NOT crack it with common passwords. Good! Your password is safer.")

def check_link(url, quiet=False):
    if not quiet:
        print(f"Bot: Checking {url} ...")
    score = 0
    reasons = []
    url_lower = url.lower()
    if url_lower.startswith("http://"):
        score += 2
        reasons.append("Uses HTTP not HTTPS - not secure")
    elif not url_lower.startswith("https://"):
        score += 1
        reasons.append("No HTTPS - be careful")
    if re.search(r"http[s]?://\d+\.\d+\.\d+\.\d+", url_lower):
        score += 3
        reasons.append("Uses IP address instead of real name - classic phishing!")
    if "@" in url_lower:
        score += 3
        reasons.append("Has @ symbol - hacker hides real site after @")
    if url_lower.count(".") >= 4:
        score += 2
        reasons.append("Too many dots - fake subdomain trick")
    for word in ["login", "verify", "free", "urgent", "account-suspended", "secure-login"]:
        if word in url_lower and url_lower.count(".") >= 2:
            score += 1
            reasons.append(f"Contains suspicious word '{word}'")
            break
    for fake in ["faceb00k", "g00gle", "paypa1", "amaz0n", "apple-id"]:
        if fake in url_lower:
            score += 3
            reasons.append(f"Misspelled brand '{fake}' - fake site!")
    if any(x in url_lower for x in ["bit.ly", "tinyurl", "t.co"]):
        score += 1
        reasons.append("URL shortener - hides real destination")
    if not quiet:
        if score >= 5:
            print(f"Bot: DANGER! Phishing score {score}/10 - DO NOT CLICK!")
        elif score >= 2:
            print(f"Bot: SUSPICIOUS! Phishing score {score}/10 - Be very careful!")
        else:
            print(f"Bot: LOOKS SAFE! Phishing score {score}/10")
        for r in reasons:
            print(f"Bot: - {r}")
        if score < 2:
            print("Bot: Still, always double-check the spelling!")
    return score

def check_network(quiet=False):
    if not quiet:
        print("Bot: Checking your network...")
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        if not quiet:
            print(f"Bot: Your computer name: {hostname}")
            print(f"Bot: Your local IP: {local_ip}")
    except:
        print("Bot: Could not get local IP")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        s.connect(("8.8.8.8", 53))
        if not quiet:
            print("Bot: Internet: CONNECTED - You are online")
        s.close()
    except:
        print("Bot: Internet: NOT CONNECTED")
    if not quiet:
        print("Bot: Let's check WiFi safety - answer yes/no")
    score = 0
    q1 = input("Bot: Are you on PUBLIC WiFi (cafe, school, airport)? yes/no: ").lower().strip()
    if q1 in ["yes", "y"]:
        if not quiet:
            print("Bot: - Public WiFi is RISKY - hackers can spy!")
    else:
        score += 1
        if not quiet:
            print("Bot: - Good, private WiFi is safer")
    q2 = input("Bot: Are you using a VPN? yes/no: ").lower().strip()
    if q2 in ["yes", "y"]:
        score += 2
        if not quiet:
            print("Bot: - Great! VPN hides you from hackers")
    else:
        if not quiet:
            print("Bot: - No VPN? Avoid banking on public WiFi!")
    q3 = input("Bot: Is your WiFi password-protected (not open)? yes/no: ").lower().strip()
    if q3 in ["yes", "y"]:
        score += 1
        if not quiet:
            print("Bot: - Good, password WiFi is better")
    else:
        if not quiet:
            print("Bot: - Open WiFi with no password = DANGEROUS!")
    q4 = input("Bot: Do you use HTTPS (lock icon) on websites? yes/no: ").lower().strip()
    if q4 in ["yes", "y"]:
        score += 1
        if not quiet:
            print("Bot: - Perfect! HTTPS protects your data")
    else:
        if not quiet:
            print("Bot: - Always look for the lock icon!")
    if not quiet:
        print(f"Bot: WiFi Safety Score: {score}/5")
        if score >= 4:
            print("Bot: SAFE! Your network habits are strong!")
        elif score >= 2:
            print("Bot: MEDIUM! Be careful, turn on VPN on public WiFi")
        else:
            print("Bot: DANGER! Don't do banking on this WiFi!")
    return score

def check_file(filename, quiet=False):
    if not quiet:
        print(f"Bot: Checking file: {filename}")
    filename_lower = filename.lower().strip()
    score = 0
    reasons = []
    if filename_lower.count(".") >= 2:
        parts = filename_lower.split(".")
        if parts[-2] in ["pdf", "jpg", "png", "doc", "docx", "mp3", "mp4"] and parts[-1] in ["exe", "bat", "scr", "vbs", "js", "msi"]:
            score += 5
            reasons.append(f"DOUBLE EXTENSION trick! Looks like .{parts[-2]} but really .{parts[-1]} - VIRUS!")
    dangerous = [".exe", ".bat", ".scr", ".vbs", ".js", ".msi", ".com", ".pif"]
    for ext in dangerous:
        if filename_lower.endswith(ext):
            score += 3
            reasons.append(f"Ends with {ext} - this can run code on your PC!")
            break
    for word in ["free", "crack", "keygen", "invoice", "urgent", "gift", "prize"]:
        if word in filename_lower:
            score += 1
            reasons.append(f"Contains suspicious word '{word}' - hackers use this to trick you")
            break
    if os.path.exists(filename.strip()):
        size = os.path.getsize(filename.strip())
        if not quiet:
            print(f"Bot: File exists here! Size: {size} bytes")
            with open(filename.strip(), "rb") as f:
                file_hash = hashlib.md5(f.read()).hexdigest()
            print(f"Bot: File MD5: {file_hash}")
    else:
        if not quiet:
            print("Bot: File not in this folder - checking name only (that's okay for test)")
    if not quiet:
        if score >= 5:
            print(f"Bot: DANGER! Malware score {score}/10 - DO NOT OPEN! Delete it!")
        elif score >= 2:
            print(f"Bot: SUSPICIOUS! Malware score {score}/10 - Be very careful, scan it first!")
        else:
            print(f"Bot: LOOKS SAFE! Malware score {score}/10")
        for r in reasons:
            print(f"Bot: - {r}")
        if score < 2:
            print("Bot: Still, only open files from people you trust!")
    return score

def security_report():
    print("Bot: ==========================================")
    print("Bot: STARTING FULL SECURITY REPORT...")
    print("Bot: Date:", datetime.datetime.now().strftime("%A, %d %B %Y %H:%M"))
    if name:
        print(f"Bot: User: {name}")
    print("Bot: ==========================================")
    total_score = 0
    max_score = 0
    # 1. Password
    print("\nBot: [1/5] PASSWORD CHECK")
    pwd = input("Bot: Type a password to test: ")
    p_score, tips = check_password(pwd)
    print(f"Bot: Password: {p_score}/5")
    total_score += p_score
    max_score += 5
    # 2. WiFi
    print("\nBot: [2/5] WIFI CHECK")
    w_score = check_network(quiet=True)
    print(f"Bot: WiFi: {w_score}/5")
    total_score += w_score
    max_score += 5
    # 3. Link
    print("\nBot: [3/5] PHISHING CHECK")
    url = input("Bot: Paste a link you got recently: ")
    l_score = check_link(url, quiet=True)
    # Convert: low phishing score = good. So invert: 10 - score, then /2 to make out of 5
    l_good = max(0, 5 - (l_score // 2))
    print(f"Bot: Link safety: {l_good}/5 (phishing danger was {l_score}/10)")
    total_score += l_good
    max_score += 5
    # 4. File
    print("\nBot: [4/5] FILE CHECK")
    fname = input("Bot: Type a filename you downloaded: ")
    f_score = check_file(fname, quiet=True)
    f_good = max(0, 5 - (f_score // 2))
    print(f"Bot: File safety: {f_good}/5 (malware danger was {f_score}/10)")
    total_score += f_good
    max_score += 5
    # 5. Ports
    print("\nBot: [5/5] PORT SCAN")
    open_count = scan_ports("127.0.0.1", quiet=True)
    p_good = max(0, 5 - open_count)
    print(f"Bot: Ports: {p_good}/5 - {open_count} open ports found")
    total_score += p_good
    max_score += 5
    # FINAL
    print("\nBot: ==========================================")
    print(f"Bot: FINAL SECURITY SCORE: {total_score}/{max_score}")
    percent = int(total_score / max_score * 100)
    print(f"Bot: {percent}% SECURE")
    if percent >= 80:
        print("Bot: EXCELLENT! You are a Cyber Pro! Keep it up!")
    elif percent >= 60:
        print("Bot: GOOD! A few fixes and you will be very safe!")
    elif percent >= 40:
        print("Bot: MEDIUM! Hackers could get in - fix password + use VPN!")
    else:
        print("Bot: DANGER! You need to fix your security NOW!")
    print("Bot: ==========================================")
    print("Bot: Report by Hajj Security Bot - Day 9 Project")

while True:
    user_input = input("You: ").lower()
    if user_input == "bye":
        print("Bot: Bye! Stay safe online!")
        break
    elif "security report" in user_input or "full scan" in user_input or "report" in user_input:
        security_report()
    elif "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can I help you today?")
    elif "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip().title()
        print(f"Bot: Nice to meet you, {name}!")
    elif "cia" in user_input or "triad" in user_input:
        print("Bot: CIA Triad = Confidentiality, Integrity, Availability.")
    elif "phishing" in user_input:
        print("Bot: Phishing is a fake email/message that tricks you to click a link and steal your password. Try 'check link' to test a link!")
    elif "white hat" in user_input or "black hat" in user_input or "gray hat" in user_input:
        print("Bot: White Hat = good hacker. Black Hat = bad hacker. Gray Hat = in-between.")
    elif "man in the middle" in user_input or "man-in-the-middle" in user_input:
        print("Bot: Man-in-the-Middle is when a hacker spies between you and WiFi. Use VPN.")
    elif "dos" in user_input or "denial of service" in user_input:
        print("Bot: DoS Attack floods a website so nobody can use it.")
    elif "check wifi" in user_input or "check network" in user_input or "wifi" in user_input:
        check_network()
    elif "check file" in user_input or "malware" in user_input:
        fname = input("Bot: Type the filename to check (e.g. photo.jpg.exe): ")
        check_file(fname)
    elif "scan" in user_input or "port" in user_input:
        host = input("Bot: Which host to scan? Type 127.0.0.1 for your own PC: ")
        if not host:
            host = "127.0.0.1"
        scan_ports(host.strip())
    elif "check link" in user_input or "check url" in user_input:
        url = input("Bot: Paste the link to check: ")
        check_link(url.strip())
    elif user_input.startswith("http://") or user_input.startswith("https://"):
        check_link(user_input.strip())
    elif "crack" in user_input:
        h = input("Bot: Paste a MD5 or SHA256 hash to crack: ")
        crack_hash(h.strip())
    elif "hash" in user_input:
        pwd = input("Bot: Type a password to hash (won't be saved): ")
        hash_password(pwd)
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
        print("Bot: Try: 'security report', 'scan ports', 'check password', 'hash password', 'crack hash', 'check link', 'check wifi', 'check file'")
    elif "thank" in user_input:
        print("Bot: You're welcome!")
    else:
        print("Bot: Interesting! Tell me more... Type 'help' for ideas.")
