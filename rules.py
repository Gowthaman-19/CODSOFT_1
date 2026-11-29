
RULES = [
    {
        "intent": "name_query",
        "patterns": [
            r"\bwhat is my name\b",
            r"\bdo you know my name\b",
            r"\bwho am i\b"
        ],
        "responses": [
            "Your name is {name}!",
            "I remember you, {name}!"
        ],
        "priority": 10
    },

    {
        "intent": "name_intro",
        "patterns": [
            r"\bmy name is (\w+)\b",
            r"\bcall me (\w+)\b",
            r"\bi am (?!fine\b|good\b|great\b|happy\b|sad\b)(\w+)\b"
        ],
        "responses": [
            "Nice to meet you, {name}!",
            "Hello {name}! It's great to meet you."
        ],
        "priority": 9
    },

    {
        "intent": "farewell",
        "patterns": [
            r"\b(bye|goodbye|see you|quit|exit)\b"
        ],
        "responses": [
            "Goodbye! Have a wonderful day!",
            "See you again! Take care."
        ],
        "priority": 8
    },

    {
        "intent": "greeting",
        "patterns": [
                    r"\b(hi|hello|hey|howdy|good morning|good afternoon|good evening)\b"
                ],
        "responses": [
            "{greeting}! How can I help you?",
            "{greeting}! Nice to talk to you."
        ],
        "priority": 7
    },

    {
        "intent": "how_are_you",
        "patterns": [
            r"\bhow are you\b",
            r"\bhow are you doing\b"
        ],
        "responses": [
            "I'm doing great! How about you?",
            "I'm fine, thanks for asking!"
        ],
        "priority": 6
    },

    {
        "intent": "feeling",
        "patterns": [
            r"\bi am (fine|good|great|happy|sad|tired)\b",
            r"\bi feel (happy|sad|tired|good)\b"
        ],
        "responses": [
            "I'm glad you shared that with me.",
            "Thanks for telling me! Would you like to talk about it?"
        ],
        "priority": 5
    },

    
{
    "intent": "hobby_intro",
    "patterns": [
        r"\bmy hobbies are (.+)",
        r"\bmy hobby is (.+)",
        r"\b(.+?) is also my hobby\b",
        r"\b(.+?) is my hobby\b",
        r"\bmy hobby includes (.+)",
        r"\bi like (.+)",
        r"\bi love (.+)",
        r"\bi enjoy (.+)"
    ],
    "responses": [
        "That's interesting! I'll remember {hobby} as your hobby.",
        "Awesome! {hobby} sounds like a great hobby."
    ],
    "priority": 10
},


    {
        "intent": "education",
        "patterns": [
            r"\b(study|studying|college|school|university|exam)\b"
        ],
        "responses": [
            "Education is the key to knowledge. What are you studying?",
            "Keep learning and improving your skills!"
        ],
        "priority": 4
    },

    {
        "intent": "joke",
        "patterns": [
            r"\b(joke|make me laugh|funny)\b"
        ],
        "responses": [
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why do programmers prefer dark mode? Because light attracts bugs!"
        ],
        "priority": 4
    },

    {
        "intent": "thanks",
        "patterns": [
            r"\b(thank you|thanks|thank u)\b"
        ],
        "responses": [
            "You're welcome!",
            "Happy to help!"
        ],
        "priority": 4
    },

    {
        "intent": "about",
        "patterns": [
            r"\bwho are you\b",
            r"\bwhat are you\b",
            r"\byour name\b"
        ],
        "responses": [
            "I'm ChatBuddy, a simple rule-based chatbot built using Python.",
            "I'm ChatBuddy! I'm here to have a friendly conversation."
        ],
        "priority": 3
    },

    {
        "intent": "help",
        "patterns": [
            r"\b(help|what can you do|topics)\b"
        ],
        "responses": [
            "You can talk to me about greetings, hobbies, education, "
            "jokes, feelings, or ask me about myself."
        ],
        "priority": 2
    },

    {
        "intent": "hobby_query",
        "patterns": [
            r"\bwhat is my hobby\b",
            r"\bwhat are my hobbies\b",
            r"\bdo you remember my hobby\b"
        ],
        "responses": [
            "Your hobby is {hobby}!",
            "I remember! You enjoy {hobby}."
        ],
        "priority": 11
    },

    {
        "intent": "hobby_intro",
        "patterns": [
            r"\bmy hobby is (.+)",
            r"\bi like (.+)",
            r"\bi love (.+)",
            r"\bi enjoy (.+)",
            r"\bplaying (.+)"
        ],
        "responses": [
            "That's interesting! I'll remember that you enjoy {hobby}.",
            "Awesome! {hobby} sounds like a great hobby."
        ],
        "priority": 10
    }
]

FALLBACK = [
    "Sorry, I didn't understand that. Could you rephrase?",
    "Interesting! Can you tell me more?",
    "I'm still learning. Try asking me something else!"
]

TOPIC_MENU = (
    "Here are some things we can discuss:\n"
    "1. Greetings\n"
    "2. Hobbies and interests\n"
    "3. Education and studies\n"
    "4. Jokes and fun\n"
    "5. Feelings and small talk\n"
    "6. Ask about me"
)
