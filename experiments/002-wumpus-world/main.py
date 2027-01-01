from wumpus.world import WumpusWorld
from wumpus.entities import Action


def display_status(world):

    print("\n" + "=" * 35)
    print("       WUMPUS WORLD")
    print("=" * 35)

    print(f"Position : {world.agent_position}")
    print(f"Direction: {world.direction.name}")
    print(f"Gold     : {world.has_gold}")
    print(f"Arrow    : {world.has_arrow}")

    percepts = world.perceive()

    print("\nPercepts:")

    active = [
        name for name, value in vars(percepts).items()
        if value
    ]

    print(", ".join(active) if active else "Nothing detected")


def main():

    world = WumpusWorld()

    commands = {
        "w": Action.MOVE_FORWARD,
        "a": Action.TURN_LEFT,
        "d": Action.TURN_RIGHT,
        "g": Action.GRAB,
        "s": Action.SHOOT,
        "c": Action.CLIMB,
    }

    print("\nWelcome to WUMPUS WORLD!")
    print("W = Forward | A = Left | D = Right")
    print("G = Grab | S = Shoot | C = Climb")
    print("Q = Quit")

    while not world.game_over:

        display_status(world)

        command = input("\nYour action: ").lower().strip()

        if command == "q":
            print("Leaving the cave...")
            break

        action = commands.get(command)

        if action is None:
            print("Invalid command!")
            continue

        world.execute(action)

    if world.game_over:
        if world.won:
            print("\nCongratulations! You escaped with the gold!")
        else:
            print("\nGame over! You failed to escape safely.")


if __name__ == "__main__":
    main()
