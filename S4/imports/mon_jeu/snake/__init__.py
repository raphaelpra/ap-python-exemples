"""Package snake : __init__.py réexporte State depuis .game (import relatif)."""

from .game import X, Y, State

__all__ = ["State", "X", "Y"]
