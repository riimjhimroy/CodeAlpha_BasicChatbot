def simple_chatbot():
    print("=== Welcome to AI Assistant Chatbot ===")
    print("Chatbot: Hello! I am a simple rule-based chatbot. Type 'bye' or 'exit' to end the chat.\n")

    # Dictionary of predefined user inputs and responses
    responses = {
        "hello": "Hi there! How can I help you today?",
        "hi": "Hello! Hope you are having a great day.",
        "how are you": "I'm just a computer program, but I'm doing great! Thanks for asking.",
        "what is your name": "I am a simple chatbot created for CodeAlpha internship.",
        "python": "Python is a versatile programming language known for its simplicity.",
        "help": "You can ask me questions like 'how are you', 'what is your name', or type 'bye' to exit."
    }

    while True:
        user_input = input("You: ").strip().lower()

        # Exit condition
        if user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a wonderful day ahead! 👋")
            break

        # Check for matched responses
        matched = False
        for pattern, response in responses.items():
            if pattern in user_input:
                print(f"Chatbot: {response}")
                matched = True
                break

        # Default response if no match found
        if not matched:
            print("Chatbot: I'm sorry, I didn't quite understand that. Type 'help' for options!")

if __name__ == "__main__":
    simple_chatbot()