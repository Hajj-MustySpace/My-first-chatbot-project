import random
import datetime

print("Hello! I'm your chatbot. Type 'bye' to exit.")
print("Tip: type 'help' to see what I can do!")

name = ""
jokes = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python cross the road? To get to the other side of the code!"
]

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot: Bye! See you soon!")
        break
    elif "hello" in user or "hi" in user:
        print("Bot: Hello! How are you today?")
    elif "my name is" in user:
        name = user.replace("my name is", "").strip().title()
        print(f"Bot: Nice to meet you, {name}!")
    elif "what is my name" in user:
        if name:
            print(f"Bot: Your name is {name}, of course!")
        else:
            print("Bot: You haven't told me your name yet. Say 'my name is...'")
    elif "name" in user:
        print("Bot: I'm Chatbot, built by Hajj on Linux!")
    elif "how are you" in user:
        print("Bot: I'm doing great, running on your Linux VM!")
    elif "joke" in user:
        print(f"Bot: {random.choice(jokes)}")
    elif "time" in user:
        now = datetime.datetime.now().strftime("%H:%M")
        print(f"Bot: The time is {now}")
    elif "date" in user:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        print(f"Bot: Today is {today}")
    elif "help" in user:
        print("Bot: I can do: hello, tell a joke, tell time/date, remember your name, and chat!")
    elif "thank" in user:
        print("Bot: You're welcome!")
    else:
        print("Bot: Interesting! Tell me more... Type 'help' for ideas.")