import random
from datetime import datetime

def chatbot():
    # Lists of responses to make the bot feel more natural
    greetings = ["Hi there!", "Hello! How can I help you?", "Hey! Nice to see you."]
    goodbyes = ["Goodbye!", "See you later!", "Have a great day!", "Bye-bye!"]
    unknowns = [
        "I'm not sure I understand that.",
        "Could you rephrase that?",
        "I'm still learning! Try asking about the time or saying hello.",
        "That's interesting, but I don't have a response for it yet!"
    ]

    print("--- CodeAlpha Enhanced Chatbot ---")
    print("(Type 'bye' to exit or 'time' to see the current clock)")

    while True:
        user_input = input("\nYou: ").lower().strip()

        # 1. Handle Greetings
        if any(word in user_input for word in ["hello", "hi", "hey", "hola"]):
            print(f"Chatbot: {random.choice(greetings)}")
        
        # 2. Handle Well-being
        elif "how are you" in user_input:
            print("Chatbot: I'm just a collection of Python strings, but I'm functioning perfectly! How about you?")
        
        # 3. Handle Time (A "cool" extra feature)
        elif "time" in user_input or "date" in user_input:
            now = datetime.now().strftime("%H:%M:%S on %Y-%m-%d")
            print(f"Chatbot: The current time and date is {now}")

        # 4. Handle Identity
        elif "name" in user_input or "who are you" in user_input:
            print("Chatbot: I am the CodeAlpha Internship Bot, version 2.0!")

        # 5. Handle Exit
        elif "bye" in user_input or "exit" in user_input:
            print(f"Chatbot: {random.choice(goodbyes)}")
            break
        
        # 6. Handle anything else
        else:
            print(f"Chatbot: {random.choice(unknowns)}")

if __name__ == "__main__":
    chatbot()