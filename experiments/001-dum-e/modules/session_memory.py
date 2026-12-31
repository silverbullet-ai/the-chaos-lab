class SessionMemory:

    def __init__(self):
        self.conversation_history = []
        self.memory = {}

    def remember(self, key, value):
        """
        Store information in session memory.
        """
        self.memory[key] = value

    def recall(self, key):
        """
        Retrieve previously stored information.
        """
        return self.memory.get(key)

    def add_message(self, role, message):
        """
        Store a message in conversation history.
        """
        self.conversation_history.append({
            "role": role,
            "message": message
        })

    def get_history(self):
        """
        Return the complete conversation history.
        """
        return self.conversation_history

    def clear_memory(self):
        """
        Clear stored information and conversation history.
        """
        self.memory.clear()
        self.conversation_history.clear()
