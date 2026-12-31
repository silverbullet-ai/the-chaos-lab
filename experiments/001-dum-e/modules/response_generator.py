import random


class ResponseGenerator:

    def __init__(self, intents):
        self.intents = intents

    def generate_response(self, intent, personality, chaos_level):
        """
        Generate a response based on intent, personality and chaos.
        """

        # Retrieve responses for the detected intent
        intent_data = next(
            (
                item for item in self.intents.get("intents", [])
                if item.get("tag") == intent
            ),
            None
        )

        responses = intent_data.get("responses", []) if intent_data else []

        if not responses:
            return "I have no idea what you just said. Impressive."

        # Select a random response
        response = random.choice(responses)

        # Apply personality behaviour
        if personality == "confused":
            response = f"Wait... {response} Are we sure about this?"

        elif personality == "dramatic":
            response = f"OH NO! {response.upper()} THIS IS CATASTROPHIC!"

        elif personality == "unhinged":
            response = f"{response} MUAHAHAHA!"

        # Apply chaos modifications
        if chaos_level >= 80:
            response = f"🚨 MAXIMUM CHAOS! {response} 🚨"

        elif chaos_level >= 60:
            response = f"Things are getting weird... {response}"

        elif chaos_level >= 40:
            response = f"Hehe... {response}"

        return response
