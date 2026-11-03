"""Une dataclass figée : qu'est-ce qui est vraiment protégé ?"""

from dataclasses import dataclass

RIGHT, UP = (1, 0), (0, -1)


@dataclass(frozen=True)
class Snake:
    body: list
    direction: tuple


s = Snake([(1, 2)], RIGHT)
print(s)
print(s == Snake([(1, 2)], RIGHT))

s.body.append((2, 2))
print(s)

s.direction = UP
print(s)
