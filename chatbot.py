import re
from datetime import datetime

EXIT_WORDS = ("bye", "goodbye", "exit", "quit")


def is_exit(text):
    return any(re.search(rf"\b{w}\b", text) for w in EXIT_WORDS)


def get_response(user_input):
    text = user_input.lower().strip()

    if is_exit(text):
        return "Goodbye!"
    elif "how are you" in text:
        return "I'm fine, thanks! How about you?"
    elif re.search(r"\b(hello|hi|hey)\b", text):
        return "Hi! How can I help you?"
    elif "your name" in text:
        return "I'm CodeBot, a simple Python chatbot."
    elif "time" in text:
        return "The time is " + datetime.now().strftime("%I:%M %p")
    elif "help" in text:
        return "Try: hello, how are you, your name, time, or bye."
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do."


def chatbot():
    print("CodeBot: Hello! Type 'help' for options or 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if not user_input.strip():
            continue
        print("CodeBot:", get_response(user_input))
        if is_exit(user_input.lower()):
            break


if __name__ == "__main__":
    chatbot()