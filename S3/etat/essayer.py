"""Un bot veut essayer un coup, avec le move du T1 (qui modifie la liste sur place)."""

X, Y = 30, 30
UP, RIGHT = (0, -1), (1, 0)


def move(snake, direction, fruit):
    """Le move du T1 : avance le serpent en modifiant la liste `snake`."""
    x, y = snake[-1]
    head = (x + direction[0], y + direction[1])
    if not (0 <= head[0] < X and 0 <= head[1] < Y):
        return "out-of-board"
    if head in snake:
        return "self-bite"
    snake.append(head)
    if head == fruit:
        return "ate"
    snake.pop(0)
    return "moved"


def is_safe(snake, direction, fruit):
    """Le coup est-il sans danger ? On l'essaie, pour voir."""
    test = snake
    status = move(test, direction, fruit)
    return status not in ("self-bite", "out-of-board")


snake = [(10, 15), (11, 15), (12, 15)]
print(is_safe(snake, UP, (0, 0)))
print(snake)
