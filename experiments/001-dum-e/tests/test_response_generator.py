import json

from modules.response_generator import ResponseGenerator


# Load the intent dataset
with open("data/intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)


# Initialise the response generator
generator = ResponseGenerator(intents)


# Test different combinations
test_cases = [
    ("greeting", "genius", 10),
    ("greeting", "confused", 30),
    ("compliment", "dramatic", 50),
    ("insult", "unhinged", 70),
    ("random", "genius", 95)
]


for intent, personality, chaos_level in test_cases:

    response = generator.generate_response(
        intent,
        personality,
        chaos_level
    )

    print(f"\nIntent: {intent}")
    print(f"Personality: {personality}")
    print(f"Chaos Level: {chaos_level}")
    print(f"DUM-E: {response}")
    print("-" * 60)
