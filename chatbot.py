# Basic Chatbot

def chatbot_response(user_input):

    user_input = user_input.lower()

    # Greetings
    if user_input == "hello" or user_input == "hi":
        return "👋 Hello! How can I help you?"

    # Asking chatbot status
    elif user_input == "how are you":
        return "😊 I'm fine, thanks for asking!"

    # Asking chatbot name
    elif user_input == "what is your name":
        return "🤖 I am a Python Chatbot."

    # Help option
    elif user_input == "help":
        return "📌 You can ask me simple questions like hello, how are you, bye."

    # Thank you
    elif user_input == "thank you":
        return "🙏 You're welcome!"

    # Exit chatbot
    elif user_input == "bye":
        return "👋 Goodbye! Have a nice day."

    # Unknown input
    else:
        return "❓ Sorry, I don't understand that."

# Main Program
print("🤖 Welcome to Basic Chatbot")
print("Type 'bye' to exit.\n")

while True:

    user_message = input("You: ")

    response = chatbot_response(user_message)

    print("Bot:", response)

    # Stop chatbot if user says bye
    if user_message.lower() == "bye":
        break