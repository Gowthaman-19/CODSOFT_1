
from chatbot import Chatbot
from preprocess import clean_text


def main():

    bot = Chatbot()

    print("=" * 45)
    print("       WELCOME TO CHATBUDDY")
    print("=" * 45)

    print("Bot: Hello! I am ChatBuddy.")
    print("Bot: Let's have a friendly conversation.")
    print("Bot: Type 'bye', 'quit', or 'exit' to stop.")
    
    while True:

        user_input = input("\nYou: ")

        response = bot.get_response(user_input)

        print("Bot:", response)

        # Exit condition
        cleaned = clean_text(user_input)

        if cleaned in ["bye", "goodbye", "quit", "exit"]:
            break

    print("\nChatBuddy: Conversation ended. Take care!")


if __name__ == "__main__":
    main()
