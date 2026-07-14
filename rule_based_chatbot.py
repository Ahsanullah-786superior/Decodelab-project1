"""
DecodeLabs - Artificial Intelligence Internship
Project 1: Rule-Based AI Chatbot

Spec (from the "Logic Skeleton" slide):
  [x] INPUT LOOP    - Continuous 'while' cycle
  [x] SANITIZATION  - Handle case & whitespace
  [x] KNOWLEDGE BASE- Dictionary with 5+ intents
  [x] FALLBACK      - Default response for unknowns
  [x] EXIT STRATEGY - Clean break command
"""

# -----------------------------
# PHASE 1: Knowledge Base (Process / Logic Skeleton)
# Using a dictionary instead of an if-elif ladder = O(1) lookup
# instead of O(n) linear scan (see "Algorithmic Efficiency" slide).
# -----------------------------
responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! What can I do for you?",
    "how are you": "I'm just a bunch of if-else logic, but I'm doing great!",
    "what is your name": "I'm RuleBot, DecodeLabs' Project 1 chatbot.",
    "what can you do": "I can respond to a few predefined commands. Try 'help'.",
    "help": "Available commands: hello, how are you, what is your name, "
            "what can you do, bye/exit/quit.",
}

# Commands that trigger a clean break of the loop (Kill Command)
EXIT_COMMANDS = {"bye", "exit", "quit"}

FALLBACK_RESPONSE = "I do not understand. Type 'help' to see what I can do."


def sanitize(raw_input: str) -> str:
    """PHASE 1: Input & Sanitization - normalize case and strip whitespace."""
    return raw_input.lower().strip()


def get_response(clean_input: str) -> str:
    """PROCESS: Intent matching via dictionary .get() (lookup + fallback)."""
    return responses.get(clean_input, FALLBACK_RESPONSE)


def main():
    print("RuleBot: Hello! I'm your rule-based chatbot. Type 'bye' to exit.")

    # THE HEARTBEAT: The Infinite Loop - stays alive until the Kill Command
    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        if clean_input in EXIT_COMMANDS:
            print("RuleBot: Goodbye! Have a great day.")
            break  # Kill Command

        reply = get_response(clean_input)
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    main()
