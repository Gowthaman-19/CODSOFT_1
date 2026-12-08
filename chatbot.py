
import re
import random
from sentiment import detect_sentiment
from datetime import datetime

from rules import RULES, FALLBACK, TOPIC_MENU
from preprocess import clean_text
from context import ConversationContext


class Chatbot:

    def __init__(self):
        self.context = ConversationContext()

    def get_greeting(self, text=None):
        if text:
            if re.search(r"\bgood morning\b", text):
                return "Good morning"
            if re.search(r"\bgood afternoon\b", text):
                return "Good afternoon"
            if re.search(r"\bgood evening\b", text):
                return "Good evening"

        hour = datetime.now().hour

        if hour < 12:
            return "Good morning"
        elif hour < 17:
            return "Good afternoon"
        else:
            return "Good evening"

    def detect_intent(self, text):
        matches = []

        for rule in RULES:
            for pattern in rule["patterns"]:
                match = re.search(pattern, text)

                if match:
                    matches.append(
                        (rule, match)
                    )
                    break

        if not matches:
            return None, None

        # Select the highest-priority intent
        matches.sort(
            key=lambda item: item[0]["priority"],
            reverse=True
        )

        return matches[0]

    def get_response(self, user_input):

        cleaned = clean_text(user_input)

        # Handle empty messages
        if not cleaned:
            return "Please type something so we can chat!"

        result = self.detect_intent(cleaned)

        # Handle unknown input
        if result == (None, None):
            sentiment = detect_sentiment(cleaned)

            if sentiment == "positive":
                return "That's wonderful! Keep smiling! 😊"

            if sentiment == "negative":
                return "I'm sorry to hear that. Would you like to talk about it?"

            self.context.increment_fallback()

            if self.context.fallback_count >= 2:
                self.context.reset_fallback()
                return random.choice(FALLBACK) + "\n\n" + TOPIC_MENU

            if self.context.fallback_count == 1:
                return FALLBACK[0]

        rule, match = result
        intent = rule["intent"]

        self.context.update(intent)
        self.context.reset_fallback()

        # Remember multiple hobbies
        if intent == "hobby_intro":
            hobby = match.group(1).strip()

            hobby = re.sub(
                r"\s+is also my hobby$|\s+is my hobby$",
                "",
                hobby
            ).strip()

            self.context.set_hobby(hobby)

            return f"Great! I'll remember {hobby} as one of your hobbies."

        # Answer hobby questions
        if intent == "hobby_query":
            hobbies = self.context.get_hobbies()

            if hobbies:
                return f"Your hobbies are {hobbies}!"

            return "You haven't told me your hobbies yet."

        # Handle user name introduction
        if intent == "name_intro":
            name = match.group(1)
            self.context.set_name(name)

        # Handle asking for the user's name
        if intent == "name_query":
            if self.context.user_name:
                return random.choice(rule["responses"]).format(
                    name=self.context.user_name
                )
            else:
                return "You haven't told me your name yet!"

        # Select a random predefined response
        response = random.choice(rule["responses"])

        # Fill context variables
        response = response.format(
            name=self.context.user_name or "friend",
            greeting=self.get_greeting(cleaned)
        )

        return response
