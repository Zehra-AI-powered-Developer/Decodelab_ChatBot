# Project 1: Rule-Based AI Chatbot
# DecodeLabs Industrial Training Kit

# Step 1: Knowledge base (5+ intents required)
responses = {
    # Greetings
    "hello": "Hi there! Welcome, I'm glad you stopped by. How can I help you today?",
    "hi": "Hey! Good to see you. What would you like to talk about?",
    "hey": "Hey there! I'm listening — go ahead and ask me something.",
    "good morning": "Good morning! Hope your day is off to a great start.",
    "good evening": "Good evening! How has your day been so far?",

    # Small talk / getting to know the bot
    "how are you": "I'm just a bunch of if-else statements, but I'm doing great! How about you?",
    "your name": "I'm RuleBot, your friendly logic-based assistant.",
    "who are you": "I'm RuleBot — a simple rule-based chatbot built for the DecodeLabs internship project.",
    "who made you": "I was built by an intern at DecodeLabs, following the Project 1 spec.",
    "what can you do": "I can chat with you, answer a few basic questions, and guide you through this conversation. Type 'help' anytime to see what I understand.",

    # Guidance / small helpful things
    "help": "Here's what you can try: say 'hello' to greet me, ask 'your name' or 'what can you do', or type 'bye' whenever you're ready to leave.",
    "thanks": "You're very welcome! Let me know if there's anything else you'd like to ask.",
    "thank you": "Anytime! Happy to help.",

    # Exit
    "bye": "It was really nice chatting with you. Take care, and have a wonderful day ahead!",
}

EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye", "see you"}


def get_response(user_input: str) -> str:
    """Step 3: Look up a response with a fallback (the .get() pattern)."""
    return responses.get(
        user_input,
        "Hmm, I don't quite understand that yet. Try 'help' to see what I can do."
    )


def main():
    print("Bot: Hello there! Welcome to RuleBot.")
    print("Bot: You can greet me, ask about me, or type 'help' to see what I understand.")
    print("Bot: Whenever you're ready to leave, just type 'bye'.\n")

    # Step 4: The infinite loop (the 'heartbeat') with a kill command
    while True:
        raw_input_text = input("You: ")

        # Step 2: Sanitization — normalize case and whitespace
        clean_input = raw_input_text.lower().strip()

        if clean_input in EXIT_COMMANDS:
            print("Bot:", responses.get("bye", "Goodbye! Have a great day."))
            break

        reply = get_response(clean_input)
        print("Bot:", reply)


if __name__ == "__main__":
    main()