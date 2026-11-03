# turn protège la règle du demi-tour ; une affectation directe la contourne.

LEFT, RIGHT = (-1, 0), (1, 0)


class Snake:
    def __init__(self, body, direction):
        self.body = body
        self.direction = direction

    def turn(self, direction):
        dx, dy = direction
        # pas de demi-tour
        if (-dx, -dy) != self.direction:
            self.direction = direction


snake1 = Snake([(1, 2), (2, 2)], RIGHT)
snake1.turn(LEFT)
print(snake1.direction)

snake1.direction = LEFT
print(snake1.direction)
