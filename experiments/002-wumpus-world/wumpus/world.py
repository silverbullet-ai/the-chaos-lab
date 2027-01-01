from wumpus.entities import (
    Position,
    Direction,
    Action,
    Percepts,
)


class WumpusWorld:

    SIZE = 4

    def __init__(self):
        self.agent_position = (0, 0)
        self.direction = Direction.EAST

        self.wumpus_position = (2, 0)
        self.gold_position = (3, 0)

        self.pits = {
            (0, 2),
            (2, 2),
            (3, 3),
        }

        self.wumpus_alive = True
        self.has_gold = False
        self.has_arrow = True

        self.game_over = False
        self.won = False

        self.bump = False
        self.scream = False

    def is_valid_position(self, position: Position) -> bool:
        x, y = position

        return (
            0 <= x < self.SIZE
            and 0 <= y < self.SIZE
        )

    def get_adjacent_cells(
        self, position: Position
    ) -> set[Position]:

        x, y = position

        neighbors = {
            (x + 1, y),
            (x - 1, y),
            (x, y + 1),
            (x, y - 1),
        }

        return {
            cell for cell in neighbors
            if self.is_valid_position(cell)
        }

    def perceive(self) -> Percepts:

        adjacent = self.get_adjacent_cells(
            self.agent_position
        )

        breeze = any(
            cell in self.pits
            for cell in adjacent
        )

        stench = (
            self.wumpus_alive
            and self.wumpus_position in adjacent
        )

        glitter = (
            self.agent_position == self.gold_position
            and not self.has_gold
        )

        return Percepts(
            breeze=breeze,
            stench=stench,
            glitter=glitter,
            bump=self.bump,
            scream=self.scream,
        )

    def turn_left(self):

        directions = list(Direction)
        index = directions.index(self.direction)

        self.direction = directions[
            (index - 1) % 4
        ]

    def turn_right(self):

        directions = list(Direction)
        index = directions.index(self.direction)

        self.direction = directions[
            (index + 1) % 4
        ]

    def move_forward(self):

        movements = {
            Direction.NORTH: (0, 1),
            Direction.EAST: (1, 0),
            Direction.SOUTH: (0, -1),
            Direction.WEST: (-1, 0),
        }

        dx, dy = movements[self.direction]

        x, y = self.agent_position
        target = (x + dx, y + dy)

        self.bump = False

        if not self.is_valid_position(target):
            self.bump = True
            return

        self.agent_position = target

        if target in self.pits:
            self.game_over = True

        elif (
            target == self.wumpus_position
            and self.wumpus_alive
        ):
            self.game_over = True

    def grab(self):

        if self.agent_position == self.gold_position:
            self.has_gold = True

    def shoot(self):

        if not self.has_arrow:
            return

        self.has_arrow = False
        self.scream = False

        movements = {
            Direction.NORTH: (0, 1),
            Direction.EAST: (1, 0),
            Direction.SOUTH: (0, -1),
            Direction.WEST: (-1, 0),
        }

        dx, dy = movements[self.direction]

        x, y = self.agent_position

        while True:
            x += dx
            y += dy

            if not self.is_valid_position((x, y)):
                break

            if (
                (x, y) == self.wumpus_position
                and self.wumpus_alive
            ):
                self.wumpus_alive = False
                self.scream = True
                break

    def climb(self):

        if self.agent_position == (0, 0):
            self.game_over = True
            self.won = self.has_gold

    def execute(self, action: Action):

        if self.game_over:
            return

        self.scream = False

        if action == Action.MOVE_FORWARD:
            self.move_forward()

        elif action == Action.TURN_LEFT:
            self.turn_left()

        elif action == Action.TURN_RIGHT:
            self.turn_right()

        elif action == Action.GRAB:
            self.grab()

        elif action == Action.SHOOT:
            self.shoot()

        elif action == Action.CLIMB:
            self.climb()
