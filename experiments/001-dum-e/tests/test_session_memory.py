from modules.session_memory import SessionMemory


# Initialise session memory
memory = SessionMemory()


# Test key-value memory
memory.remember("name", "Aahish")
memory.remember("favourite_colour", "Black")

print("Remembered name:", memory.recall("name"))
print("Favourite colour:", memory.recall("favourite_colour"))


# Test conversation history
memory.add_message("user", "Hello DUM-E!")

memory.add_message(
    "dum-e",
    "Ah! My favourite human has arrived."
)

memory.add_message("user", "My name is Aahish.")

print("\nConversation History:")

for entry in memory.get_history():
    print(f"{entry['role']}: {entry['message']}")


# Test missing information
print("\nUnknown information:", memory.recall("age"))


# Test clearing memory
memory.clear_memory()

print("\nMemory after clearing:")
print("Stored information:", memory.memory)
print("Conversation history:", memory.conversation_history)
