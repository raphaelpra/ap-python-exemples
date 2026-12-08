"""Le module snake.render (importe .game par import relatif)."""

from .game import X, Y


def draw():
    print(f"plateau {X} × {Y}")
