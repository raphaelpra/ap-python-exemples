"""Closure sur l'exemple distance_after : emporter head et fruit dans la clé de tri."""

UP, DOWN, LEFT, RIGHT = (0, -1), (0, +1), (-1, 0), (+1, 0)
moves = [UP, DOWN, LEFT, RIGHT]


def distance_from(head, fruit):
    def distance_after(d):
        x, y = head[0] + d[0], head[1] + d[1]
        return abs(fruit[0] - x) + abs(fruit[1] - y)

    return distance_after


print(sorted(moves, key=distance_from((5, 5), (8, 3))))
print(sorted(moves, key=distance_from((5, 5), (2, 8))))
