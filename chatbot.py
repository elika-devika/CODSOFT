print("Welcome to AI Chatbot!")

while True:

    user = input("You: ").lower()

    if "hello" in user:
        print("Bot: Hello! Nice to meet you.")

    elif "how are you" in user:
        print("Bot: I am doing great!")

    elif "name" in user:
        print("Bot: My name is CodSoft AI Bot.")

    elif "ai" in user:
        print("Bot: AI stands for Artificial Intelligence.")

    elif "python" in user:
        print("Bot: Python is a programming language.")

    elif "thank" in user:
        print("Bot: You're welcome!")

    elif "bye" in user:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")