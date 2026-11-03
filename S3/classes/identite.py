# Deux objets égaux ? Le même objet ? Devinez avant de lancer.

UP, RIGHT = (0, -1), (1, 0)


class Snake:
    def __init__(self, body, direction):
        self.body = body
        self.direction = direction

    def turn(self, direction):
        self.direction = direction


snake1 = Snake([(1, 2), (2, 2)], RIGHT)
snake2 = Snake([(1, 2), (2, 2)], RIGHT)
same = snake1

print(snake1.body == snake2.body)
print(snake1 == snake2)
print(snake1 is same)

same.turn(UP)
print(snake1.direction)
