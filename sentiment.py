
POSITIVE_WORDS = [
    "happy", "great", "good", "awesome",
    "excited", "wonderful", "excellent",
    "love", "amazing", "fantastic"
]

NEGATIVE_WORDS = [
    "sad", "bad", "angry", "upset",
    "tired", "depressed", "lonely",
    "worried", "stressed", "hate"
]


def detect_sentiment(text):
    words = text.lower().split()

    positive_count = sum(
        1 for word in words if word in POSITIVE_WORDS
    )

    negative_count = sum(
        1 for word in words if word in NEGATIVE_WORDS
    )

    if positive_count > negative_count:
        return "positive"

    elif negative_count > positive_count:
        return "negative"

    else:
        return "neutral"
