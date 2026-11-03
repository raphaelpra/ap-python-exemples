"""Deux serpents, deux coups : dans quel ordre les jouer ?"""

# Le serpent A va à droite, vers (3, 5). Le serpent B monte : sa queue est en (3, 5).
a = [(1, 5), (2, 5)]
b = [(3, 5), (3, 4)]


def advance(snake, head, others):
    """Avance `snake` vers `head`, sauf si la case est occupée par l'un des `others`."""
    if any(head in other for other in others):
        return "mort"
    snake.append(head)
    snake.pop(0)
    return "vivant"


print("A d'abord :", advance(a, (3, 5), [a, b]), advance(b, (3, 3), [a, b]))

a = [(1, 5), (2, 5)]
b = [(3, 5), (3, 4)]
print("B d'abord :", advance(b, (3, 3), [a, b]), advance(a, (3, 5), [a, b]))
