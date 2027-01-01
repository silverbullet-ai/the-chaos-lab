from wumpus.world import WumpusWorld
from wumpus.entities import Action, Direction


def test_initial_position():
    world = WumpusWorld()

    assert world.agent_position == (0, 0)


def test_initial_direction():
    world = WumpusWorld()

    assert world.direction == Direction.EAST


def test_forward_movement():
    world = WumpusWorld()

    world.execute(Action.MOVE_FORWARD)

    assert world.agent_position == (1, 0)


def test_wall_collision():
    world = WumpusWorld()

    world.direction = Direction.WEST
    world.execute(Action.MOVE_FORWARD)

    assert world.agent_position == (0, 0)
    assert world.bump is True


def test_breeze_detection():
    world = WumpusWorld()

    world.agent_position = (0, 1)

    assert world.perceive().breeze is True


def test_stench_detection():
    world = WumpusWorld()

    world.agent_position = (1, 0)

    assert world.perceive().stench is True


def test_gold_detection():
    world = WumpusWorld()

    world.agent_position = (3, 0)

    assert world.perceive().glitter is True


def test_wumpus_can_be_killed():
    world = WumpusWorld()

    world.agent_position = (1, 0)
    world.direction = Direction.EAST

    world.execute(Action.SHOOT)

    assert world.wumpus_alive is False
    assert world.scream is True
    assert world.has_arrow is False


def test_pit_causes_death():
    world = WumpusWorld()

    world.agent_position = (0, 1)
    world.direction = Direction.NORTH

    world.execute(Action.MOVE_FORWARD)

    assert world.game_over is True
    assert world.won is False
