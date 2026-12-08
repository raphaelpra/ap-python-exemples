"""lambda : trier des tuples (x, y) par y, par x, ou par x décroissant."""

points = [(2, 7), (5, 1), (1, 4)]


def par_y(p):
    return p[1]


print(sorted(points, key=par_y))
print(sorted(points, key=lambda p: p[1]))
print(sorted(points, key=lambda p: p[0]))
print(sorted(points, key=lambda p: -p[0]))
