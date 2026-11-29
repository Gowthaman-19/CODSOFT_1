
class ConversationContext:

    def __init__(self):
        self.user_name = None
        self.hobbies = []
        self.favorite_subject = None

        self.last_intent = None
        self.turn_count = 0
        self.fallback_count = 0

    def update(self, intent):
        self.last_intent = intent
        self.turn_count += 1

    def set_name(self, name):
        self.user_name = name.capitalize()

    def set_hobby(self, hobby):
        if hobby.lower() not in [h.lower() for h in self.hobbies]:
            self.hobbies.append(hobby)

    def get_hobbies(self):
        if self.hobbies:
            return ", ".join(self.hobbies)
        return None

    def set_subject(self, subject):
        self.favorite_subject = subject

    def reset_fallback(self):
        self.fallback_count = 0

    def increment_fallback(self):
        self.fallback_count += 1
