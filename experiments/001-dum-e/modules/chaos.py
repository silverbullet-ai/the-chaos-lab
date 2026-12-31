import random

class ChaosEngine:

    def __init__(self):
        self.chaos_level = 0

    def generate_chaos(self):
        """
        Generate a random chaos score between 0 and 100.
        """
        self.chaos_level = random.randint(0, 100)
        return self.chaos_level

    def get_chaos_description(self):
        """
        Describe the current chaos level.
        """
        if self.chaos_level <= 20:
            return "Calm"

        elif self.chaos_level <= 40:
            return "Mild"

        elif self.chaos_level <= 60:
            return "Chaotic"

        elif self.chaos_level <= 80:
            return "Unstable"

        else:
            return "Maximum Chaos"
