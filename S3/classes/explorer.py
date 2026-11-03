# Le Snake de S2 et un Boid miniature, à ouvrir dans la console :
#     uv run python -i explorer.py
# -i : Python exécute le fichier, puis garde la console ouverte (sortir : exit()).

UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)


class Snake:
    def __init__(self, body, direction):
        self.body = body  # une liste de cases ; la tête est à la fin
        self.direction = direction

    def head(self):
        return self.body[-1]

    def turn(self, direction):
        dx, dy = direction
        # pas de demi-tour
        if (-dx, -dy) != self.direction:
            self.direction = direction


class Sprite:  # un Sprite miniature
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def draw(self):
        print(f"dessiné en ({self.x}, {self.y})")


class Boid(Sprite):
    def update(self):
        self.x += 10


snake1 = Snake([(1, 2), (2, 2)], RIGHT)
snake2 = Snake([(9, 4), (8, 4)], LEFT)
boid = Boid(0, 0)
