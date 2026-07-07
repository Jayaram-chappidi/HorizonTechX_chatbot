def chatbot():
    print("🤖 Simple Chatbot")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ").strip().lower()

        if user_input == "hello" or user_input == "hi":
            print("Bot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks! How about you?")

        elif user_input == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python programming.")

        elif user_input == "thank you" or user_input == "thanks":
            print("Bot: You're welcome!")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that. Please try another question.")
chatbot()