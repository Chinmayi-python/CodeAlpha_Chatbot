def chatbot():
    print("🤖 Bot: Hi! I’m a simple bot. Type 'bye' to exit.")

    while True:
        user = input("You: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hello! How can I help you?")
        elif user == "how are you":
            print("Bot: I'm fine, thanks! How about you?")
        elif user == "bye" or user == "exit":
            print("Bot: Goodbye! Have a great day!")
            break
        else:
            print("Bot: Sorry, I didn’t understand that. Try 'hello', 'how are you', or 'bye'.")

chatbot()