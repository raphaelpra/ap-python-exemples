"""Trier les coups du serpent : le plus près du fruit d'abord."""

UP, DOWN, LEFT, RIGHT = (0, -1), (0, +1), (-1, 0), (+1, 0)

head = (5, 5)
fruit = (8, 3)
moves = [UP, DOWN, LEFT, RIGHT]


def distance_after(d):
    """Distance au fruit (à vol d'oiseau, sur la grille) après le coup d."""
    x, y = head[0] + d[0], head[1] + d[1]
    return abs(fruit[0] - x) + abs(fruit[1] - y)


print(sorted(moves, key=distance_after))
print(sorted(moves, key=lambda d: abs(fruit[0] - head[0] - d[0]) + abs(fruit[1] - head[1] - d[1])))
print(min(moves, key=distance_after))
