# Lire remonte jusqu'à la classe ; écrire reste dans l'objet.


class Snake:
    speed = 1  # un attribut de classe

    def __init__(self, body):
        self.body = body


snake1 = Snake([(1, 2)])
snake2 = Snake([(9, 4)])

snake1.speed = 5
print(snake1.speed, snake2.speed, Snake.speed)

Snake.speed = 9
print(snake1.speed, snake2.speed, Snake.speed)
