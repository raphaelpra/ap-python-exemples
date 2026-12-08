"""Point d'entrée du package : uv run python -m snake (depuis mon_jeu/)."""

from .game import X, Y, State

print(f"Jeu Snake lancé ({X} × {Y}), état initial : {State()}")
