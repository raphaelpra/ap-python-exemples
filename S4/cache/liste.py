"""La même chose, avec un corps en liste. Que se passe-t-il, et quand ?"""

from dataclasses import dataclass
from functools import cache

RIGHT = (1, 0)


@dataclass(frozen=True)
class Snake:
    body: list
    direction: tuple


@cache
def size(snake):
    return len(snake.body)


s = Snake([(1, 2), (2, 2)], RIGHT)
print("créé")
print(size(s))
