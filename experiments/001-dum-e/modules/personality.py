import random
from enum import Enum


class PersonalityState(Enum):
    GENIUS = "genius"
    CONFUSED = "confused"
    DRAMATIC = "dramatic"
    UNHINGED = "unhinged"


class PersonalityEngine:

    def __init__(self):
        self.states = {
            PersonalityState.GENIUS: {
                "description": "Surprisingly intelligent and logical.",
                "style": "Respond confidently and provide sensible answers."
            },

            PersonalityState.CONFUSED: {
                "description": "Uncertain about absolutely everything.",
                "style": "Sound confused, ask questionable questions."
            },

            PersonalityState.DRAMATIC: {
                "description": "Treats minor events as major catastrophes.",
                "style": "Exaggerate situations and be unnecessarily dramatic."
            },

            PersonalityState.UNHINGED: {
                "description": "Chaotic, unpredictable and overconfident.",
                "style": "Give bizarre, unexpected and ridiculously confident responses."
            }
        }

        self.current_state = PersonalityState.GENIUS

    def select_state(self):
        """
        Randomly select DUM-E's next personality state.
        """

        self.current_state = random.choice(
            list(PersonalityState)
        )

        return self.current_state

    def get_state_description(self, state=None):
        """
        Return a description of the selected personality state.
        """

        if state is None:
            state = self.current_state

        return self.states[state]["description"]

    def get_response_style(self, state=None):
        """
        Return instructions describing how DUM-E should behave.
        """

        if state is None:
            state = self.current_state

        return self.states[state]["style"]
