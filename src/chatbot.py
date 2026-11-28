print("Hello! I'm your chatbot. Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot: Bye! See you soon!")
        break
    elif "hello" in user or "hi" in user:
        print("Bot: Hello! How are you today?")
    elif "name" in user:
        print("Bot: I'm Chatbot, built by Hajj on Linux!")
    elif "how are you" in user:
        print("Bot: I'm doing great, running on your Linux VM!")
    else:
        print("Bot: Interesting! Tell me more...")
