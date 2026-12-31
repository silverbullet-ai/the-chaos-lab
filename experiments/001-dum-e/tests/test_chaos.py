from modules.chaos import ChaosEngine

dum_e = ChaosEngine()

for _ in range(10):
    level = dum_e.generate_chaos()

    print(
        f"Chaos Level: {level}/100 | "
        f"Behaviour: {dum_e.get_chaos_description()}"
    )