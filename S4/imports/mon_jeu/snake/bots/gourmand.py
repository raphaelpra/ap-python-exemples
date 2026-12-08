"""Essayez les deux depuis mon_jeu/ :
  uv run snake/bots/gourmand.py          -> ImportError (import relatif sans parent)
  uv run python -m snake.bots.gourmand   -> fonctionne !
"""

from ..game import X, Y

print(f"Bot gourmand prêt sur un plateau {X} × {Y}")
