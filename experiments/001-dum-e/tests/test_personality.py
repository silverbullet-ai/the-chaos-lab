from modules.personality import PersonalityEngine

dum_e = PersonalityEngine()

print("Initial state:", dum_e.current_state.value)

for _ in range(5):
    state = dum_e.select_state()

    print("\nPersonality:", state.value)
    print("Description:", dum_e.get_state_description())
    print("Behaviour:", dum_e.get_response_style())