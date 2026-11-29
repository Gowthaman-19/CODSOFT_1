
# ChatBuddy - Rule-Based Chatbot

## Project Description
ChatBuddy is a simple conversational chatbot developed
using Python. It uses predefined rules, regular expressions,
and conditional logic to identify user intentions and
generate appropriate responses.

## Features
- Greeting and farewell detection
- User name recognition
- Basic conversation memory
- Small talk and jokes
- Education-related conversations
- Regex-based intent matching
- Random response selection
- Fallback responses
- Time-aware greetings

## Technologies Used
- Python
- Regular Expressions (re)
- Random module
- Pytest

## Project Structure

ChatBuddy/
    main.py
    chatbot.py
    rules.py
    preprocess.py
    context.py
    tests/
        test_chatbot.py
    README.md

## Installation

Install Python 3.x.

Install pytest:

pip install pytest

## Execution

Run the chatbot:

python main.py

## Testing

Run the test cases:

pytest -v

## Limitations
1. Cannot understand unseen phrases.
2. Responses depend on predefined rules.
3. Does not understand the actual meaning of sentences.
4. Large rule databases become difficult to maintain.
5. Cannot learn automatically from conversations.

## Future Enhancements
- Add keyword scoring.
- Integrate sentiment analysis.
- Store conversation history.
- Load rules from JSON.
- Develop a graphical interface using Tkinter.
- Develop a web interface using Flask.
- Explore machine learning-based chatbot models.
