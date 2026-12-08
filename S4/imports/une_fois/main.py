"""uv run main.py : combien de fois voit-on « game chargé » ?"""

import sys

import bot
import render

print(sys.modules["game"])
print(bot.game is render.game)
