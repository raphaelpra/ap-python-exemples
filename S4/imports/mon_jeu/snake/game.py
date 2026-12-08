"""Le module snake.game."""

from dataclasses import dataclass

X, Y = 20, 20


@dataclass(frozen=True)
class State:
    turn: int = 0
