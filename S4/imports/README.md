# S4 — Quand l'import se passe mal (et packages)

Devinez le résultat **avant** de lancer chaque commande :

| Dossier | Commande(s) à essayer | Ce qu'on observe |
|---|---|---|
| `dossier/` | `cd dossier && uv run outils/taille.py` puis `uv run python -m outils.taille` | `sys.path[0]` = dossier du fichier vs dossier courant (`-m`) |
| `mon_jeu/` | `cd mon_jeu && uv run snake/bots/gourmand.py` puis `uv run python -m snake.bots.gourmand` puis `uv run python -m snake` | packages (`__init__.py`, `__main__.py`), imports relatifs (`.game`, `..game`) |
| `ombre/` | `cd ombre && uv run snake.py` | un `random.py` local masque la bibliothèque standard |
| `circulaire/` | `cd circulaire && uv run main.py` | import circulaire `game` ↔ `render` |
| `copie/` | `cd copie && uv run main.py` | `from game import score` copie le nom au moment de l'import (`0` puis `2`) |
| `une_fois/` | `cd une_fois && uv run main.py` | `sys.modules` : `game` n'est chargé qu'une fois (`bot.game is render.game`) |
