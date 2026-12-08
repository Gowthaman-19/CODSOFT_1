
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from chatbot import Chatbot


@pytest.fixture
def bot():
    return Chatbot()


@pytest.mark.parametrize("message", [
    "Hello!",
    "Hi",
    "Hey there",
    "Good morning"
])
def test_greeting(bot, message):
    response = bot.get_response(message)
    assert any(word in response.lower()
               for word in ["hello", "morning", "afternoon",
                            "evening", "nice"])


@pytest.mark.parametrize("message", [
    "How are you?",
    "How are you doing?",
])
def test_small_talk(bot, message):
    assert bot.get_response(message)


@pytest.mark.parametrize("message", [
    "Tell me a joke",
    "Make me laugh",
    "Say something funny"
])
def test_jokes(bot, message):
    assert "?" in bot.get_response(message)


@pytest.mark.parametrize("message", [
    "I love studying",
    "Tell me about college",
    "I have an exam"
])
def test_education(bot, message):
    assert bot.get_response(message)


@pytest.mark.parametrize("message", [
    "What is your name?",
    "Who are you?",
    "What are you?"
])
def test_about(bot, message):
    assert "chatbuddy" in bot.get_response(message).lower()


@pytest.mark.parametrize("message", [
    "Thanks",
    "Thank you",
    "Thank u"
])
def test_thanks(bot, message):
    assert bot.get_response(message)


def test_name_memory(bot):
    bot.get_response("My name is Asha")
    response = bot.get_response("What is my name?")
    assert "Asha" in response


def test_no_false_positive(bot):
    response = bot.get_response("this is odd")
    assert "sorry" in response.lower() or "learning" in response.lower()


def test_empty_input(bot):
    response = bot.get_response("")
    assert "type something" in response.lower()


def test_mixed_case(bot):
    response = bot.get_response("HELLO!!!")
    assert response


def test_fallback_menu(bot):
    bot.get_response("random unknown message")
    response = bot.get_response("another unknown sentence")
    assert "discuss" in response.lower()


def test_farewell(bot):
    response = bot.get_response("bye")
    assert "goodbye" in response.lower() or "see you" in response.lower()
