def chatbot():
    print("Hello! Mi tuza Chatbot aahe. Bye lihiles ki mi band hoil.")
    while True:
        user = input("Tu: ").lower()
        if "hello" in user or "hi" in user:
            print("Bot: Hello! Kasa aahes?")
        elif "bye" in user:
            print("Bot: Bye! Bhetu parat!")
            break
        else:
            print("Bot: Mala samajla nahi, parat bol.")

chatbot()
