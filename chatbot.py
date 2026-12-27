# my chat bot
responses = {
    "hello": "Hello! How are you?",
    "how are you": "I am fine!",
    "what is python": "Python is a programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI.",
    "what is data science": "Data Science involves analyzing data.",
    "who created python": "Python was created by Guido van Rossum.",
    "bye": "Goodbye!"
}


def chatbot_response(user_message):

    if user_message in responses:
        return responses[user_message]

    else:
        return "Sorry, I don't understand."


print("Welcome to My Rule-Based Chatbot!")
print("Type 'bye' to exit.")

while True:

    try:
        message = input("You: ").strip().lower()

        if not message:
            print("Bot: Please enter something.")
            continue

        response = chatbot_response(message)

        print("Bot:", response)

        if message == "bye":
            break

    except (EOFError, KeyboardInterrupt):
        print("\nBot: Chat ended. Goodbye!")
        break