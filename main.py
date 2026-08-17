def chatbot():
    print("================================")
    print("       Welcome to MiniBot 🤖")
    print("================================")
    print("Type 'bye' or 'end' to exit.\n")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "bye" or user_input == "end":
            print("MiniBot: Goodbye! Have a great day! 👋")
            break

        elif user_input == "hi" or user_input == "hii" or user_input == "hello":
            print("MiniBot: Hello! How can I help you? 😊")

        elif user_input == "how are you":
            print("MiniBot: I'm fine, thanks for asking! 😊")

        elif user_input == "what is your name" or user_input == "what's your name":
            print("MiniBot: My name is MiniBot 🤖")

        elif user_input == "help":
            print("MiniBot: You can ask me:")
            print("- Hi / Hello")
            print("- How are you")
            print("- What is your name")
            print("- Bye / End")

        elif user_input == "thank you" or user_input == "thanks":
            print("MiniBot: You're welcome! 😊")

        else:
            print("MiniBot: Sorry, I don't understand that yet.")
            print("MiniBot: Type 'help' to see what I can answer.")
chatbot()
        