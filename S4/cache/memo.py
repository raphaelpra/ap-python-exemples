"""@cache : la fonction se souvient de ses résultats, rangés par arguments."""

from dataclasses import dataclass
from functools import cache

RIGHT = (1, 0)


@dataclass(frozen=True)
class Snake:
    body: tuple
    direction: tuple


@cache
def size(snake):
    print("  je calcule pour", snake.body)
    return len(snake.body)


s = Snake(((1, 2), (2, 2)), RIGHT)
print(size(s))
print(size(s))
print(size(Snake(((1, 2), (2, 2)), RIGHT)))
print(size.cache_info())
